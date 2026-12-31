"""Measure build intermediates without changing files or enabling compression."""
from .inventory import ROOT,D,all_rows,receipt,read,put
import ctypes,os,shutil

def size(f):
    if os.name!='nt':return f.stat().st_size
    high=ctypes.c_ulong()
    n=ctypes.windll.kernel32.GetCompressedFileSizeW(str(f),ctypes.byref(high))
    if (n & 0xffffffff)==0xffffffff:return f.stat().st_size
    return (high.value<<32)+(n&0xffffffff)

def measure(v):
    key=v['proposed_id']
    board=ROOT/'parts'/key
    folder=board/'data_not_in_git'
    if (folder.resolve()!=folder or not folder.is_relative_to(ROOT/'parts')
            or read(ROOT/'config/part_details'/key/'working.yaml')['catalogue_expansion']['key']!=v['key']):
        raise ValueError('Unowned scratch directory')
    files=[p for p in folder.rglob('*') if p.is_file() and p.stat().st_size>=262144 and p.resolve()==p]
    result=dict(large_scratch_bytes=sum(p.stat().st_size for p in files),compressed_bytes=sum(size(p) for p in files),
                normalized_bytes=sum(p.stat().st_size for p in (board/'oomp_normalized').rglob('*') if p.is_file()),
                free_bytes=shutil.disk_usage(ROOT).free)
    put(D/'storage'/(v['key']+'.json'),result)
    return result

if __name__=='__main__':
    for row in all_rows():
        if (D/'checks'/(row['key']+'.json')).exists():
            print(row['key'],measure(receipt(row)),flush=True)
