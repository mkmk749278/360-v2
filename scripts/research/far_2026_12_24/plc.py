from an import *; from walk import wk; import build as b, multiprocessing as mp
def job(a):
    s,g,mode=a;K=b.rd(s,'5m',b.AL[5:]);_,u=np.unique(K[:,0],return_index=True);K=K[u];T,O,H,L,C=[K[:,i].copy() for i in range(5)]
    r=np.random.default_rng(abs(hash(s))%9999);o=[]
    for x in g.itertuples():
        v=[]
        for k in range(6):
            tt=x.t+int(r.integers(48,24*9))*36e5
            if mode=='month':
                p=pd.Timestamp(x.t-1,unit='ms');m0=pd.Timestamp(p.year,p.month,1).value//10**6;tt=m0+int(r.integers(0,p.days_in_month*24))*36e5
            i=int(np.searchsorted(T,tt))
            if i<len(T)-576 and i>0 and T[i]==tt:
                E=O[i];S=E*(1-x.side*x.risk/100);v.append(wk(O,H,L,C,i,x.side,E,S,E+x.side*2*abs(E-S),0)[0])
        o.append(np.mean(v) if v else np.nan)
    return pd.Series(o,index=g.index)
if __name__=='__main__':
    d=load();q=(d.tf==60)&(d.side<0)&d.e24;f=(d.tf==5)&(d['rank']==1)
    d['grp']=np.where(q,'C1',np.where(f&(d.side>0),'FAR L',np.where(f&(d.side<0),'FAR S','')))
    d=d[d.grp!=''];d=pd.concat([g.sample(min(len(g),9000),random_state=1) for _,g in d.groupby('grp')])
    for mode in('month','after'):
      with mp.Pool(4) as P: d['pl']=pd.concat(P.map(job,[(s,g,mode) for s,g in d.groupby('sym')],chunksize=4))
      d['ex']=d.m2-d.pl;print(mode)
      for n,g in list(d.groupby('grp'))+[('C2',d[(d.grp=='C1')&d.e72])]:
        for p,k in(('disc',g[g.disc]),('hold',g[~g.disc]),('all',g)):
            k=k.dropna(subset=['ex']);a,z=ci(k,'ex');print(' ',n,p,len(k),f'signal {k.m2.mean():+.3f} random {k.pl.mean():+.3f} excess {k.ex.mean():+.3f} [{a:+.2f},{z:+.2f}]')
