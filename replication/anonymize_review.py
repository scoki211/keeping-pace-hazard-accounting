"""An anonymous plain-directory review export is produced without changing sources."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import zipfile
import zlib

IDENTITIES = dict(author=['Jack Scott', 'Jack_Scott', 'Jack-Scott', 'Jack.Scott', 'JackScott', 'Scott, Jack', 'J.Scott', 'J. Scott'],
                  user=['scoki64p', 'kjs0nenz'],
                  institution=['University of Otago', 'Department of Psychology', 'Otago'])
IDENTITY_BRANCH = ''.join('|(?P<'+category+'>'+ '|'.join(re.escape(value).replace(r'\ ', r'\s+') for value in values)+')'
                          for category, values in IDENTITIES.items())
PATTERN = re.compile(
    r'(?P<path>/(?:Users|home)/[A-Za-z0-9._-]+(?:/[^\s\'"<>]*)?)'
    r'|(?P<email>[A-Za-z0-9_.+%-]{1,64}@(?:[A-Za-z0-9.-]{1,253}\.[A-Za-z]{2,}|localhost))'
    r'|(?P<orcid>(?:https?://orcid\.org/)?\d{4}-\d{4}-\d{4}-\d{3}[\dX])'
    + IDENTITY_BRANCH
    + r'|(?P<machine>[A-Za-z0-9_.-]{0,64}(?:MacBook|iMac|Mac-mini)[A-Za-z0-9_.-]{0,64}\.local)', re.I)
EMAIL_BRANCH = r'|(?P<email>[A-Za-z0-9_.+%-]{1,64}@(?:[A-Za-z0-9.-]{1,253}\.[A-Za-z]{2,}|localhost))'
MACHINE_BRANCH = r'|(?P<machine>[A-Za-z0-9_.-]{0,64}(?:MacBook|iMac|Mac-mini)[A-Za-z0-9_.-]{0,64}\.local)'
PATTERNS = {}
for has_email in [False, True]:
    for has_machine in [False, True]:
        source = PATTERN.pattern
        if not has_email:
            source = source.replace(EMAIL_BRANCH, '')
        if not has_machine:
            source = source.replace(MACHINE_BRANCH, '')
        PATTERNS[(has_email, has_machine)] = re.compile(source, re.I)


def pattern_for(text):
    return PATTERNS[('@' in text, '.local' in text.lower())]


TOKENS = dict(path='[PATH]', email='[EMAIL]', orcid='[ORCID]', author='[AUTHOR]',
              user='[USER]', institution='[INSTITUTION]', machine='[MACHINE]')
TERMS = {'scoki64p': '[USER]', 'kjs0nenz': '[USER]', 'Jack Scott': '[AUTHOR]',
         'jack.scott@otago.ac.nz': '[EMAIL]', 'Otago': '[INSTITUTION]', 'codex@localhost': '[EMAIL]'}
CHANGES = {}
PDF_RECORDS = []
BINARY_RECORDS = []
CACHE = {}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def scrub(text):
    def replacement(match):
        token = TOKENS[match.lastgroup]
        TERMS[match.group()] = token
        return token
    return pattern_for(text).sub(replacement, text)


def pdf_scrub(data, location):
    import pymupdf
    doc = pymupdf.open(stream=data, filetype='pdf')
    original_metadata = doc.metadata or {}
    metadata = {k: scrub(str(v)) for k, v in original_metadata.items()}
    redactions = 0
    had_xmp = bool(doc.get_xml_metadata())
    changed = metadata != original_metadata or had_xmp
    for page in doc:
        text = page.get_text('text')
        matches = list(pattern_for(text).finditer(text))
        rectangles = []
        for match in matches:
            old = match.group()
            token = scrub(old)
            boxes = page.search_for(old)
            if not boxes:
                raise ValueError('Unlocated visible PDF identifier in '+location)
            for box in boxes:
                rectangles.append((box, token))
        for box, token in rectangles:
            page.add_redact_annot(box, text=token, fontsize=5, fill=(1,1,1), cross_out=False)
        if rectangles:
            page.apply_redactions(images=0, graphics=0, text=0)
            redactions += len(rectangles)
            changed = True
    if changed:
        doc.set_metadata(metadata)
        doc.del_xml_metadata()
        result = doc.tobytes(garbage=4, deflate=True, preserve_metadata=1)
    else:
        result = data
    PDF_RECORDS.append(dict(path=location, metadata_checked=True, visible_redactions=redactions,
                            metadata_changed=metadata != original_metadata, xmp_removed=had_xmp))
    doc.close()
    return result


def png_scrub(data):
    result = data[:8]
    offset = 8
    while offset < len(data):
        size = struct.unpack('>I', data[offset:offset+4])[0]
        kind = data[offset+4:offset+8]
        payload = data[offset+8:offset+8+size]
        original = payload
        if kind == b'tEXt':
            payload = scrub(payload.decode('latin-1')).encode('latin-1')
        elif kind == b'zTXt':
            key, rest = payload.split(b'\x00',1)
            text = zlib.decompress(rest[1:]).decode('latin-1')
            changed = scrub(text)
            if changed != text:
                payload = key+b'\x00'+rest[:1]+zlib.compress(changed.encode('latin-1'))
        elif kind == b'iTXt':
            key, rest = payload.split(b'\x00',1)
            compressed, method = rest[0], rest[1]
            language, translated, text = rest[2:].split(b'\x00',2)
            raw = zlib.decompress(text) if compressed else text
            changed = scrub(raw.decode('utf-8')).encode('utf-8')
            if changed != raw:
                encoded = zlib.compress(changed) if compressed else changed
                payload = key+b'\x00'+bytes([compressed,method])+language+b'\x00'+translated+b'\x00'+encoded
        if payload == original:
            result += data[offset:offset+12+size]
        else:
            result += struct.pack('>I', len(payload))+kind+payload+struct.pack('>I', zlib.crc32(kind+payload)&0xffffffff)
        offset += 12+size
    return result


def convert(data, location):
    key = sha(data)
    if key in CACHE and not data.startswith(b'PK\x03\x04'):
        return CACHE[key]
    if data.startswith(b'PK\x03\x04'):
        source = zipfile.ZipFile(io.BytesIO(data))
        buffer = io.BytesIO()
        changed = False
        members = []
        for info in source.infolist():
            raw = source.read(info) if not info.is_dir() else b''
            name = scrub(info.filename)
            converted = convert(raw, location+'!'+info.filename) if raw else raw
            changed |= name != info.filename or converted != raw or bool(info.comment) or bool(info.extra)
            members.append((info, name, raw, converted))
        if changed or source.comment:
            with zipfile.ZipFile(buffer, 'w') as target:
                target.comment = scrub(source.comment.decode('utf-8', 'replace')).encode()
                for info, name, raw, converted in members:
                    out = zipfile.ZipInfo(name, date_time=info.date_time)
                    out.compress_type = info.compress_type
                    out.external_attr = info.external_attr
                    out.create_system = info.create_system
                    target.writestr(out, converted)
                    if converted != raw:
                        CHANGES[location+'!'+name] = dict(before_sha256=sha(raw), after_sha256=sha(converted), kind='archive member')
            result = buffer.getvalue()
        else:
            result = data
    elif data.startswith(b'%PDF'):
        result = pdf_scrub(data, location)
    elif data.startswith(b'\x89PNG\r\n\x1a\n'):
        result = png_scrub(data)
    else:
        try:
            result = scrub(data.decode('utf-8')).encode('utf-8')
        except UnicodeDecodeError:
            result = data
            encodings = [('utf-8', rb'[\x20-\x7e]{4,}'),
                         ('utf-16-be', rb'(?:\x00[\x20-\x7e]){4,}'),
                         ('utf-16-le', rb'(?:[\x20-\x7e]\x00){4,}')]
            for encoding, run_pattern in encodings:
                for run in list(re.finditer(run_pattern, result)):
                    text = run.group().decode(encoding)
                    def neutral(match):
                        token = TOKENS[match.lastgroup]
                        TERMS[match.group()] = token
                        if len(token) > len(match.group()):
                            token = '[ID]'
                        return token+'_'*(len(match.group())-len(token))
                    changed = pattern_for(text).sub(neutral, text).encode(encoding)
                    if changed != run.group():
                        assert len(changed) == len(run.group())
                        result = result[:run.start()]+changed+result[run.end():]
                        BINARY_RECORDS.append(dict(path=location, operation='fixed-length neutral replacement', encoding=encoding))
    CACHE[key] = result
    return result


def verify(data, location, findings):
    if data.startswith(b'PK\x03\x04'):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for info in archive.infolist():
                if PATTERN.search(info.filename):
                    findings.append(location+'!filename')
                if not info.is_dir():
                    verify(archive.read(info), location+'!'+info.filename, findings)
        return
    if data.startswith(b'%PDF'):
        import pymupdf
        document = pymupdf.open(stream=data, filetype='pdf')
        texts = [json.dumps(document.metadata or {}), document.get_xml_metadata()]
        texts += [page.get_text('text') for page in document]
        if any(pattern_for(text).search(text) for text in texts):
            findings.append(location+' PDF text/metadata')
        document.close()
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        from PIL import Image
        with Image.open(io.BytesIO(data)) as picture:
            if any(PATTERN.search(v) for v in picture.info.values() if isinstance(v,str)):
                findings.append(location+' PNG metadata')
    try:
        text = data.decode('utf-8')
        if pattern_for(text).search(text):
            findings.append(location)
    except UnicodeDecodeError:
        lowered = data.lower()
        for term in TERMS:
            if len(term) >= 5 and any(term.lower().encode(encoding) in lowered for encoding in ['utf-8','utf-16-be','utf-16-le']):
                findings.append(location+' binary term')
                break


def export(root, destination, terms_path, report_path):
    if destination.exists():
        raise FileExistsError(destination)
    files = subprocess.check_output(['git', '-C', str(root), 'ls-files', '--cached', '--others', '--exclude-standard', '-z']).decode().split('\0')
    files = sorted({p for p in files if p and p != 'ANON_TERMS.txt' and (root/p).is_file()})
    destination.mkdir(parents=True)
    for rel in files:
        data = (root/rel).read_bytes()
        new_name = scrub(rel)
        result = convert(data, new_name)
        target = destination/new_name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(result)
        if result != data or new_name != rel:
            CHANGES[new_name] = dict(before_sha256=sha(data), after_sha256=sha(result), kind='file')
    CHANGES['REPOSITORY_MANIFEST.json'] = dict(before_sha256=sha((root/'REPOSITORY_MANIFEST.json').read_bytes()), after_sha256=None, kind='new self-excluding anonymous package manifest')
    mirrored_report = None
    if report_path.is_relative_to(root):
        relative = str(report_path.relative_to(root))
        mirrored_report = destination/relative
        CHANGES[relative] = dict(before_sha256=sha((root/relative).read_bytes()) if (root/relative).is_file() else None, after_sha256=None, kind='mirror of generated anonymization report; its hash is in the anonymous manifest')
    altered = sorted(key for key in CHANGES if '!' not in key)
    summary = dict(status='PASS', source_files=len(files), altered_files=altered, changed_locations=CHANGES,
                   identifier_matches_remaining=0, git_directory_present=False, pdf_checks=PDF_RECORDS,
                   binary_redactions=BINARY_RECORDS, historical_hashes_invalidated=altered,
                   terms_list='kept outside this export to avoid reintroducing identifiers',
                   rerun_scope='Identified numerical release was rerun; no second numerical run was performed on redacted historical provenance.')
    (destination/'ANONYMIZATION.json').write_text(json.dumps(summary, indent=2)+'\n')
    if mirrored_report is not None:
        mirrored_report.parent.mkdir(parents=True, exist_ok=True)
        mirrored_report.write_text(json.dumps(summary, indent=2)+'\n')
    master = destination/'REPOSITORY_MANIFEST.json'
    rows = []
    for path in sorted(destination.rglob('*')):
        if path.is_file() and path != master:
            rows.append(dict(path=str(path.relative_to(destination)), sha256=sha(path.read_bytes()), bytes=path.stat().st_size))
    master.write_text(json.dumps(dict(kind='Current anonymous review export; self-excluding; historical manifests remain redacted records', files=rows), indent=2)+'\n')
    findings = []
    for path in destination.rglob('*'):
        if '.git' in path.parts:
            findings.append('Git directory')
        if path.is_file():
            if PATTERN.search(str(path.relative_to(destination))):
                findings.append('filename identifier')
            verify(path.read_bytes(), str(path.relative_to(destination)), findings)
    if findings:
        raise AssertionError('Anonymous export identifiers remain: '+repr(findings))
    lines = ['Identifying terms and replacements (this file is outside the anonymous export).', '']
    lines += [term+'\t'+replacement for term, replacement in sorted(TERMS.items(), key=lambda pair: pair[0].casefold())]
    lines += ['', 'Altered files and archive members:', *sorted(CHANGES)]
    terms_path.write_text('\n'.join(lines)+'\n')
    report_path.write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(dict(files=len(files), altered_files=len(altered), altered_locations=len(CHANGES), identifying_terms=len(TERMS), remaining_hits=0, PDFs=len(PDF_RECORDS)), indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--terms', required=True, type=Path)
    parser.add_argument('--report', required=True, type=Path)
    parser.add_argument('--pdf-tools', type=Path)
    args = parser.parse_args()
    if args.pdf_tools:
        sys.path.insert(0, str(args.pdf_tools.resolve()))
    export(args.source.resolve(), args.output.resolve(), args.terms.resolve(), args.report.resolve())
