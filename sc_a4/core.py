"""SC-A4 configuration, preservation gates and strict streamed table utilities."""
import csv
import hashlib
import json
import math
from pathlib import Path
from sc_a3 import pilot as a3
from sc_a2 import pilot as a2
from sc_a1 import pilot as a1
ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve().parent
CONFIG_HASH='1f255a0584ef7ab38bf590c1eb42c44493feff9d5bf3c595f854303faf590b93'


def config():
    raw=(HERE/'config.json').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=CONFIG_HASH:raise ValueError('SC-A4 frozen configuration changed')
    return json.loads(raw)


def verify_sources():
    inv=json.loads((HERE/'source_inventory.json').read_text())
    for r in inv['sources']+inv['local_preservation']:
        if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()!=r['sha256']:raise ValueError('source/local mismatch '+r['path'])
    for name in ['sc_a1','sc_a2','sc_a3']:
        for r in json.loads((ROOT/name/'ARTIFACT_SHA256.json').read_text()):
            if hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()!=r['sha256']:raise ValueError('manifest mismatch '+r['path'])
    a3.verify_sources()
    return dict(source_files=len(inv['sources']),local_files=len(inv['local_preservation']),SC_A1_manifest='PASS',SC_A2_manifest='PASS',SC_A3_manifest='PASS')


class Table:
    def __init__(self,path,schema):
        self.handle=path.open('w',newline='');self.schema=schema;self.count=0
        self.writer=csv.DictWriter(self.handle,fieldnames=schema,extrasaction='raise',lineterminator='\n');self.writer.writeheader()
    def add(self,row):
        if set(row)!=set(self.schema):raise ValueError('strict schema mismatch '+str(set(row)^set(self.schema)))
        self.writer.writerow(row);self.count+=1
    def close(self):self.handle.close()


def write(path,rows,schema):a2.write_csv(path,rows,schema)
def read(path):return a2.read_csv(path)
def direction(delta,low,high):return a2.direction(delta,low,high,config())
def geometric(h0,rate,T):return a1.geometric(h0,rate,T)

def interval_direction(low,high):
    if high['Lambda_infinity_lower']>low['Lambda_infinity_upper']:return 'increase',True
    if high['Lambda_infinity_upper']<low['Lambda_infinity_lower']:return 'decrease',True
    return 'unresolved',False
