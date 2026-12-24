from apan import *
from apwalk import series
def f(a):
    s,g=a;_,(T,*A)=series(s);O,H,L,C=A;o=[]
    for i,t,sg in g:
        j=int(np.searchsorted(T,t))
        if j>=len(T)-600 or T[j]!=t or j<2: continue
        o.append((i,*(sg*(O[j+k]/O[j]-1)*100 for k in(1,2,3,6,12,24)),sg*(O[j]/C[j-1]-1)*100,sg*(C[j-1]/O[j-1]-1)*100))
    return o
def m1(a):
    s,g=a;o=[]
    for i,t,sg in g:
        p=f'{F}d1/{s}-{t//86400000}.zip'
        if not os.path.exists(p): continue
        z=zipfile.ZipFile(p);b=z.read(z.namelist()[0]);M=pd.read_csv(io.BytesIO(b),header=0 if b[:4]==b'open' else None,usecols=[0,1,4]).to_numpy(float)
        k=int(np.searchsorted(M[:,0],t))
        if k+16<len(M) and M[k,0]==t: o.append((i,*(sg*(M[k+q,1]/M[k,1]-1)*100 for q in(1,2,3,4,5,10,15))))
    return o
if __name__=='__main__':
    d=pd.read_pickle('mv.pkl')
    G=lambda q:[(s,list(zip(x.index,x.t,x.side))) for s,x in q.groupby('sym')]
    with mp.Pool(4) as P:
        o=[x for z in P.imap_unordered(f,G(d),chunksize=2) for x in z]
        rng=np.random.default_rng(3);c=d[d.core];c=c.iloc[rng.permutation(len(c))[:16000]]
        o1=[x for z in P.imap_unordered(m1,G(c),chunksize=1) for x in z]
    a=['m5','m10','m15','m30','m60','m120','gap','sigbar'];d=d.join(pd.DataFrame(o,columns=['i']+a).set_index('i'))
    b=['x1','x2','x3','x4','x5','x10','x15'];d=d.join(pd.DataFrame(o1,columns=['i']+b).set_index('i'));d.to_pickle('mv2.pkl')
    d['m5c']=d.m5.clip(-3,3)
    for sd in(1,-1):
        for n,m in(('all',d.t>0),('mover',d.mover),('rs>15',d.rs>15)):
            q=d[(d.side==sd)&m];print(sd,n,q[a+['m5c']].mean().round(3).to_dict(),'median m5',round(q.m5.median(),3))
        q=d[(d.side==sd)&d.x1.notna()];print('  1m, core n',len(q),q[b].mean().round(3).to_dict())
        q=d[(d.side==sd)];z=q[q.l1.notna()];print('  paired eng on l1 rows',z.eng.mean().round(3),'l1',z.l1.mean().round(3),'dropped rows eng',q[q.l1.isna()].eng.mean().round(3), 'bars==0',(q.bars==0).mean().round(3))
    print(d[(d.side==1)].groupby((d.t//300000%3))[['m5','eng','l1']].mean().round(3))
