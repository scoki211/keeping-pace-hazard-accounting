"""Preserve final Figure1 artwork and run complete unchanged Figure5/6 entry points.
Historical hash guards are retained;missing inputs fail the original check.
"""
import argparse,hashlib,importlib,json,os,shutil,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from replication.replay_profiles_complete import recover_blob

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def render(figure,workspace,output,historical_source):
    if figure==1:
        # Preserve the native SVG and express intended Unicode subscripts as
        # standard SVG text spans,avoiding renderer-specific missing glyphs.
        import re
        import xml.etree.ElementTree as ET
        ns='http://www.w3.org/2000/svg'
        ET.register_namespace('',ns)
        ET.register_namespace('inkscape','http://www.inkscape.org/namespaces/inkscape')
        target=output/'Figure_1.svg'
        shutil.copyfile(target,output/'Figure_1_native.svg')
        final=workspace/'manuscript_figure_data/figure1_causal_architecture_v4.svg'
        shutil.copyfile(final,output/'Figure_1_author_original.svg')
        shutil.copyfile(final,target)
        tree=ET.parse(target);count=0
        mapping=str.maketrans({'ₜ':'t','₊':'+','₁':'1'})
        for span in list(tree.getroot().iter('{'+ns+'}tspan')):
            text=span.text or ''
            if not re.search('[ₜ₊₁]',text):continue
            parts=re.split('([ₜ₊₁]+)',text);span.text=parts[0]
            for i in range(1,len(parts),2):
                child=ET.SubElement(span,'{'+ns+'}tspan',{'baseline-shift':'sub','font-size':'70%'})
                child.text=parts[i].translate(mapping);child.tail=parts[i+1];count+=1
        tree.write(target,encoding='utf-8',xml_declaration=True)
        (output/'FONT_ADAPTATION.json').write_text(json.dumps(dict(native_preserved='Figure_1_native.svg',author_original_preserved='Figure_1_author_original.svg',author_original_sha256=digest(final),route='Author-supplied final editable SVG; native generator retained as historical prototype',output='Figure_1.svg',subscript_spans=count,scientific_text_preserved_semantically=True,original_source_edited=False,reason='U+209C glyph missing in tested native SVG font cascade;standard SVG subscript spans preserve all intended labels.'),indent=2)+'\n')
        return
    sys.path.insert(0,str(workspace))
    if figure==5:
        receipts=[]
        for row in json.loads((workspace/'manuscript_figure_data/figure5_v2_verification.json').read_text())['protected_inputs']:
            dest=workspace/row['path'];mode='unchanged_packaged_input';origin=str(ROOT/row['path'])
            if not dest.is_file():
                original=historical_source/row['path'] if historical_source else None
                dest.parent.mkdir(parents=True,exist_ok=True)
                if original and original.is_file():
                    if digest(original)!=row['sha256']:raise ValueError('Historical input hash mismatch: '+row['path'])
                    dest.symlink_to(original);mode='external_read_only_preservation_link';origin=str(original)
                elif row['path']=='manuscript_figure_data/figure4_dependence.svg' and historical_source:
                    origin=recover_blob(historical_source,row['sha256'],dest);mode='exact_local_git_blob'
                elif row['path']=='manuscript_figure_data/figure4_dependence.png':
                    candidate=os.environ.get('EXRISK_FIGURE4_PNG_REFERENCE')
                    if candidate and Path(candidate).is_file() and digest(Path(candidate))==row['sha256']:
                        dest.symlink_to(Path(candidate).resolve());mode='exact_external_artwork_link';origin=candidate
                    else:
                        # Keep it absent. The original native post-render hash check
                        # must fail, rather than substituting a regenerated PNG.
                        mode='required_historical_input_missing';origin=None
                else:raise FileNotFoundError('Required historical input: '+row['path'])
            if dest.is_file() and digest(dest)!=row['sha256']:raise ValueError('Preservation input mismatch: '+row['path'])
            receipts.append(dict(path=row['path'],sha256=row['sha256'],mode=mode,origin=origin))
        (output/'historical_dependency_receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
    name='figure5_capability_safety_exposure_v2' if figure==5 else 'plot_figure6_restraint_channels'
    native=importlib.import_module('manuscript_figure_data.'+name)
    paths=[workspace/'manuscript_figure_data'/(native.STEM+ext) for ext in ['.svg','.png']]
    if figure==5:paths.append(workspace/'manuscript_figure_data/figure5_v2_validation.json')
    for path in paths:
        if path.exists():path.unlink() # disposable artwork copies;retained originals are preserved separately
    original_save=None
    if figure==6:
        original_save=native.Image.Image.save
        def redirected_save(image,fp,*args,**kwargs):
            if isinstance(fp,(str,Path)) and str(fp)=='/private/tmp/figure6_preview.png':fp=output/'figure6_preview.png'
            return original_save(image,fp,*args,**kwargs)
        native.Image.Image.save=redirected_save
    before_argv=sys.argv;sys.argv=[str(Path(native.__file__))];success=False;error=None
    try:
        native.main();success=True
    except Exception as exc:
        error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        sys.argv=before_argv
        if original_save is not None:native.Image.Image.save=original_save
        for ext in ['svg','png']:
            path=workspace/'manuscript_figure_data'/(native.STEM+'.'+ext)
            if path.is_file():shutil.copyfile(path,output/f'Figure_{figure}.{ext}')
        names=['figure5_v2_relative_changes.csv','figure5_v2_phase_values.csv','figure5_v2_validation.json','figure6_restraint_channels.csv','figure6_verification.json','FIGURE6_VERIFICATION_LOG.md']
        for name in names:
            path=workspace/'manuscript_figure_data'/name
            if path.is_file() and ((figure==5 and name.startswith('figure5')) or (figure==6 and not name.startswith('figure5'))):shutil.copyfile(path,output/name)
        (output/'NATIVE_ROUTE.json').write_text(json.dumps(dict(figure=figure,original_main_called=True,all_original_checks_retained=True,outcome='passed' if success else 'failed',error=error,preview_path_adaptation='Only literal /private/tmp/figure6_preview.png redirected to this output directory' if figure==6 else None,scientific_sources_edited=False,scientific_trajectories_generated=0),indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--figure',required=True,type=int,choices=[1,5,6]);p.add_argument('--workspace',required=True,type=Path);p.add_argument('--output',required=True,type=Path);p.add_argument('--historical-source-root',type=Path,default=Path(os.environ['EXRISK_HISTORICAL_SOURCE_ROOT']) if os.environ.get('EXRISK_HISTORICAL_SOURCE_ROOT') else None);a=p.parse_args();render(a.figure,a.workspace.resolve(),a.output.resolve(),a.historical_source_root.resolve() if a.historical_source_root else None)
