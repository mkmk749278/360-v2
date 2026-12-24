# market matrices on 5m grid: hourly breadth, universe mean fwd returns, BTC returns; and same-minute other-coin control
import sys;from h import *
from apwalk import exits,series,EX
T0=ms('2023-12');N=(ms('2026-12')-T0)//300000
def col(s):
    K=rd(s,'5m',AL[AL.index('2023-12'):]);c=np.full(N,np.nan,np.float32);i=((K[:,0]-T0)//300000).astype(int);c[i]=K[:,4];return s,c
def oth(a):
    s,g=a;_,(T,*A)=series(s);out=[]
    for i,t,sg,dS,dT,ar in g:
        j=int(np.searchsorted(T,t))
        if j<len(T)-600 and T[j]==t: out.append((i,*exits(A,j,sg,dS/100,dT/100,ar*A[0][j])[0]))
    return out
if __name__=='__main__':
    S0=sorted({s for m in U for s in U[m]})
    with mp.Pool(4) as P:
        if not os.path.exists('mk.pkl'):
            M=dict(P.imap_unordered(col,S0,chunksize=4))
            up=np.full(N,np.nan);r1={h:np.full(N,np.nan) for h in(48,288)}
            for m in U:
                a=(ms(m)-T0)//300000;b=(nxt(m)-T0)//300000;X=np.stack([M[s] for s in U[m]]);Y=X[:,a-288:b-288]
                up[a:b]=np.nanmean(np.where(np.isnan(Y)|np.isnan(X[:,a:b]),np.nan,X[:,a:b]>Y),0)*100
                for h in r1:
                    e=min(b,N-h);r1[h][a:e]=np.nanmean(X[:,a+h:e+h]/X[:,a:e]-1,0)*100
            pickle.dump((up,r1,M['BTCUSDT'].astype(float)),open('mk.pkl','wb'));del M
        up,r1,btc=pickle.load(open('mk.pkl','rb'));d=pd.read_pickle(sys.argv[1])
        k=((d.t-T0)//300000-1).to_numpy().astype(int);sg=d.side.to_numpy()   # last closed bar
        d['br']=np.where(sg>0,up[k],100-up[k]);d['m4']=r1[48][k]*sg;d['m24']=r1[288][k]*sg
        d['b4']=(btc[k]/btc[k-48]-1)*100*sg;d['b24']=(btc[k]/btc[k-288]-1)*100*sg
        rng=np.random.default_rng(7);J=collections.defaultdict(list);mo=pd.to_datetime(d.t,unit='ms').dt.strftime('%Y-%m').to_numpy()
        ar=(d.atr15/d.entry).fillna(.01).to_numpy()
        for q in range(2):
            for i,(t,s,a,b) in enumerate(zip(d.t.to_numpy(),sg,d.dS.to_numpy(),d.dT.to_numpy())):
                u=U[mo[i]];J[u[int(rng.integers(len(u)))]].append((i,int(t),int(s),a,b,ar[i]))
        o=[x for z in P.imap_unordered(oth,J.items(),chunksize=2) for x in z]
    o=pd.DataFrame(o,columns=['i']+['o_'+e for e in EX]).groupby('i').mean();d=d.join(o);d.to_pickle(sys.argv[2]);print(d.shape,d.o_eng.notna().mean())
