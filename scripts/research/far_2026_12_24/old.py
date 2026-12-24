import sys;sys.path.insert(0,'.')
from dl import f; import concurrent.futures as cf,zipfile,os,pickle,collections
al=[f'{y}-{m:02d}' for y in(2023,2024,2025) for m in range(1,13)][6:]+['2026-01']
sys.path.insert(0,__import__('os').environ['ENGINE_REPO']);from config import SCAN_SYMBOL_BLACKLIST as BL
syms=open('syms.txt').read().split();STOCK=set(open(__import__('os').environ['ENGINE_REPO']+'/src/pair_manager.py').read().split('"'))
with cf.ThreadPoolExecutor(48) as P: print(sum(P.map(f,[(s,'1d',m) for s in syms for m in al])))
def vol(s,m):
    p=f'm/{s}-1d-{m}.zip'
    if not os.path.exists(p): return 0
    z=zipfile.ZipFile(p);return sum(float(l.split(',')[7]) for l in z.read(z.namelist()[0]).decode().splitlines() if l and l[0].isdigit())
U={}
for i in range(6,len(al)-1):
    U[al[i]]=[s for v,s in sorted(((vol(s,al[i-1]),s) for s in syms if s not in BL and (s not in STOCK or s in('BTCUSDT','ETHUSDT'))),reverse=True)[:100] if v>0]
pickle.dump(U,open('U_old.pkl','wb'));job=set()
for m,ss in U.items():
    i=al.index(m)
    for s in ss: job|={(s,'5m',x) for x in al[i-1:i+2]}|{(s,'1h',x) for x in al[i-1:i+1]}|{(s,'4h',x) for x in al[i-3:i+1]}
with cf.ThreadPoolExecutor(48) as P: print(len(job),sum(P.map(f,job)))
