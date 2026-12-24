import sys;sys.path.insert(0,'.')
from dl import f; import concurrent.futures as cf
syms=open('syms.txt').read().split()
M=[f'2025-{m:02d}' for m in range(7,13)]+[f'2026-{m:02d}' for m in range(1,12)]
with cf.ThreadPoolExecutor(48) as P: print(sum(P.map(f,[(s,'1d',m) for s in syms for m in M])))
