# do the delivered signals beat the same trade on another coin at the same minute?
import sys,os;sys.path.insert(0,os.path.abspath('..'));os.chdir('..')
import x as X,pickle; os.chdir('far');sys.path.insert(0,os.path.abspath('.'))
import numpy as np,pandas as pd,multiprocessing as mp
from walk import wk;import build as b;from an import ci
M=['2026-08','2026-09','2026-10','2026-11'];U=b.U
def ld(s):
    K=b.rd(s,'5m',M)
    if len(K)<5000: return s,None
    _,u=np.unique(K[:,0],return_index=True);K=K[u];return s,K[:,:5].copy()
if __name__=='__main__':
    V=[r for r in X.V if (r.get('dispatch_timestamp') or r['create_timestamp'])<pd.Timestamp('2026-11-28').timestamp()]
    S=sorted({r['symbol'] for r in V}|{s for m in M[1:] for s in U[m]})
    from dl import f;import concurrent.futures as cf
    with cf.ThreadPoolExecutor(32) as P: list(P.map(f,[(s,'5m',m) for s in S for m in M]))
    with mp.Pool(3) as P: D={s:k for s,k in P.map(ld,S) if k is not None}
    r0=np.random.default_rng(3);rows=[]
    def one(s,t,sg,sl,tp,be=1):
        K=D.get(s)
        if K is None: return np.nan
        i=int(np.searchsorted(K[:,0],t))
        if i<1 or i>=len(K)-576 or K[i,0]-t>3e5: return np.nan
        E=K[i,1];return wk(K[:,1],K[:,2],K[:,3],K[:,4],i,sg,E,E*(1-sg*sl),E*(1+sg*tp),be)[0]
    for r in V:
        sg=r['sg'];F=r['F'];sl=(F-r['S'])*sg/F;tp=(r['T']-F)*sg/F;t=(r.get('dispatch_timestamp') or r['create_timestamp'])*1000
        if sl<=0 or tp<=0: continue
        m=pd.Timestamp(t,unit='ms').strftime('%Y-%m');u=U.get(m)
        if not u: continue
        a=one(r['symbol'],t,sg,sl,tp)
        o=[one(u[k],t,sg,sl,tp) for k in r0.integers(0,len(u),10)]
        l=[one(r['symbol'],t+int(h)*36e5,sg,sl,tp) for h in r0.integers(24,24*8,10)]
        rows.append((r['setup_class']+' '+('L' if sg>0 else 'S'),t//864e5,a,np.nanmean(o),np.nanmean(l)))
    d=pd.DataFrame(rows,columns='p day s other later'.split()).dropna();d['eo']=d.s-d.other;d['el']=d.s-d.later
    for n,g in [('ALL',d)]+sorted(d.groupby('p'),key=lambda x:-len(x[1])):
        if len(g)<60: continue
        print(f'{n:34s} n{len(g):5d} sig {g.s.mean():+.3f} other coin {g.other.mean():+.3f} later {g.later.mean():+.3f} | vs other [{ci(g,"eo")[0]:+.2f},{ci(g,"eo")[1]:+.2f}] {g.eo.mean():+.2f} | vs later {g.el.mean():+.2f} [{ci(g,"el")[0]:+.2f},{ci(g,"el")[1]:+.2f}]')
