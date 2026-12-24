import sys;sys.path.insert(0,'.')
from dl import f; import concurrent.futures as cf,zipfile,os,pickle,collections,re
sys.path.insert(0,__import__('os').environ['ENGINE_REPO']); from config import SCAN_SYMBOL_BLACKLIST as BL
syms=open('syms.txt').read().split()
STOCK=set(open(__import__('os').environ['ENGINE_REPO']+'/src/pair_manager.py').read().split('"'))
MS=[f'2025-{m:02d}' for m in range(12,13)]+[f'2026-{m:02d}' for m in range(1,12)]
U=collections.defaultdict(list)
def vol(s,m):
    p=f'm/{s}-1d-{m}.zip'
    if not os.path.exists(p): return 0
    z=zipfile.ZipFile(p);t=z.read(z.namelist()[0]).decode().splitlines()
    return sum(float(l.split(',')[7]) for l in t if l and l[0].isdigit())
for a,b in zip(MS,MS[1:]):
    r=sorted(((vol(s,a),s) for s in syms if s not in BL and s not in STOCK or s in('BTCUSDT','ETHUSDT')),reverse=True)[:100]
    U[b]=[s for v,s in r]; print(b,round(r[99][0]/30e6),'M/day', [s for v,s in r[:100] if s not in U.get(a,[])][:40] if b!='2026-01' else [s for _,s in r])
pickle.dump(dict(U),open('U.pkl','wb'))
al=sorted(set(MS+['2025-07','2025-08','2025-09','2025-10','2025-11'])); job=set()
for m,ss in U.items():
    i=al.index(m)
    for s in ss:
        job|={(s,'5m',m),(s,'5m',al[i-1])}|{(s,'1h',x) for x in al[i-1:i+1]}|{(s,'4h',x) for x in al[max(0,i-3):i+1]}
        if i+1<len(al): job.add((s,'5m',al[i+1]))
with cf.ThreadPoolExecutor(48) as P: print(len(job),sum(P.map(f,job)))
