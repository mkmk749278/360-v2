# is the 5m jump a property of the raw candles? any 15m close > sma7, prev low tag, close>prev close, sma25>sma99 : independent vector re-implementation
from h import *
r=[]
for s in ['SOLUSDT','DOGEUSDT','WIFUSDT','ENAUSDT','SUIUSDT','PEPEUSDT','1000PEPEUSDT','AVAXUSDT','ORDIUSDT','TAOUSDT']:
    K=rd(s,'5m',AL[4:]);
    if len(K)<9000: continue
    X=res(K,15);c=pd.Series(X[:,4]);l=X[:,3];f,m,sl=[c.rolling(n).mean().to_numpy() for n in(7,25,99)];c=c.to_numpy()
    sig=np.zeros(len(c),bool);sig[1:]=(m>sl)[1:]&(np.abs(f/sl-1)>=.03)[1:]&(l[:-1]<=f[1:]*1.0035)&(c[1:]>f[1:])&(c[1:]>c[:-1])
    t=X[sig,0]+900000;i=np.searchsorted(K[:,0],t);k=i[(i<len(K)-13)];k=k[K[k,0]==t[:len(k)]];r+=list(np.c_[K[k+1,1]/K[k,1]-1,K[k+12,1]/K[k,1]-1]*100)
    u=np.arange(300,len(K)-13);print(s,len(k),np.round(np.mean(r[-len(k):],0),3))
print(len(r),np.mean(r,0))
