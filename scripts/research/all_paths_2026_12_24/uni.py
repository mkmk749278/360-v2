import sys,os,zipfile,io,pickle,collections,datetime as D
sys.path.insert(0,'../far');sys.path.insert(0,'/home/user/360-v2')
import numpy as np,pandas as pd
from dl import f
import concurrent.futures as cf
from config import SCAN_SYMBOL_BLACKLIST as BL
AL=[f'{y}-{m:02d}' for y in(2023,2024,2025,2026) for m in range(1,13)];AL=AL[8:-1]
STOCK=set(open('/home/user/360-v2/src/pair_manager.py').read().split('"'))
syms=[s for s in open('syms.txt').read().split() if s not in BL and (s not in STOCK or s in('BTCUSDT','ETHUSDT'))]
def rd1(s):
    o=[]
    for m in AL:
        p=f'm/{s}-1d-{m}.zip'
        if os.path.exists(p):
            z=zipfile.ZipFile(p);b=z.read(z.namelist()[0])
            o.append(pd.read_csv(io.BytesIO(b),header=0 if b[:4]==b'open' else None,usecols=[0,2,3,4,7]).to_numpy(float))
    return s,(np.concatenate(o) if o else np.zeros((0,5)))
if __name__=='__main__':
    U={**pickle.load(open('U_old.pkl','rb')),**pickle.load(open('U.pkl','rb'))}
    import multiprocessing as mp
    with mp.Pool(4) as P: R=dict(P.imap_unordered(rd1,syms,chunksize=20))
    MV=collections.defaultdict(list);X=[]
    for s,K in R.items():
        if len(K)<3: continue
        K=K[np.argsort(K[:,0])];dw=(K[:,0]//864e5+4)%7;we=(dw==0)|(dw==6)
        if we.sum()>5 and np.median(K[we,4][-20:])<.3*np.median(K[~we,4][-50:]): X.append(s);continue
        pc=np.r_[np.nan,K[:-1,3]];mv=((K[:,1]/pc>=1.15)|(K[:,2]/pc<=.85))&(K[:,4]>=5e6)
        for t in K[mv,0]: MV[D.datetime.fromtimestamp(t/1000,D.timezone.utc).strftime('%Y-%m')].append(s)
    MV={m:sorted(set(v)) for m,v in MV.items() if m>='2024-01'}
    pickle.dump((U,MV,X),open('../ap/uni.pkl','wb'))
    print({m:(len(v),len(set(v)-set(U.get(m,[])))) for m,v in sorted(MV.items())},'stock-like',len(X))
    job={(s,'5m',m) for m in MV for s in MV[m]}|{(s,'5m',m) for m in U for s in U[m]}
    job|={(s,'5m',AL[AL.index(m)-1]) for s,_,m in job}
    todo=[j for j in job if not os.path.exists('m/%s-%s-%s.zip'%j)]
    print(len(job),'todo',len(todo),flush=True);pickle.dump(todo,open('../ap/todo.pkl','wb'))
