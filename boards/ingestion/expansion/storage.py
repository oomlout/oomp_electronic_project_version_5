"""Keep build intermediates usable, compress only this run's ignored scratch files."""
from .inventory import ROOT,D,all_rows,receipt,read,put
import ctypes,json,os,shutil,subprocess
from boards.definitions.sources.working import checksum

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
    old={p:checksum(p) for p in files}
    if os.name=='nt' and files:
        for i in range(0,len(files),30):
            result=subprocess.run(['compact.exe','/C','/Q',*[str(p.relative_to(folder)) for p in files[i:i+30]]],cwd=folder,check=False,
                       capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW,timeout=120)
            if result.returncode:print('Some long paths not compressed',result.returncode)
    if any(checksum(p)!=digest for p,digest in old.items()):raise ValueError('Scratch digest changed')
    result=dict(large_scratch_bytes=sum(p.stat().st_size for p in files),compressed_bytes=sum(size(p) for p in files),
                normalized_bytes=sum(p.stat().st_size for p in (board/'oomp_normalized').rglob('*') if p.is_file()),
                free_bytes=shutil.disk_usage(ROOT).free)
    put(D/'storage'/(v['key']+'.json'),result)
    return result

if __name__=='__main__':
    for row in all_rows():
        if (D/'checks'/(row['key']+'.json')).exists():
            print(row['key'],measure(receipt(row)),flush=True)
