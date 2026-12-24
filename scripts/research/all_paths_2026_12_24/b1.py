from apan import *
import walk as _w
T=pd.read_csv('../ops/trades.csv');T=T[T.setup=='MOVER_TREND_PULLBACK'].copy();t=pd.to_datetime(T.entry_iso,format='ISO8601',utc=True);T['t']=(t-pd.Timestamp('1970-01-01',tz='UTC'))//pd.Timedelta('1ms')
for c in('net_pct','rebased_pnl_pct','rebased_be_at_fill_pct','entry_drift_pct'): T[c]=pd.to_numeric(T[c],errors='coerce')
T=T[(T.direction=='LONG')&(T.t<ms('2026-12'))]
B=rd('BTCUSDT','5m',AL[-7:])
def f(a):
    s,g=a;K=rd(s,'5m',AL[-7:]);o=[]
    if len(K)<600: return o
    ch=np.r_[np.full(288,np.nan),K[288:,4]/K[:-288,4]-1]*100;qv=pd.Series(K[:,6]).rolling(288).sum().to_numpy();mv=pd.Series((np.abs(ch)>=15)&(qv>=5e6)).rolling(72,min_periods=1).max().to_numpy()
    for i,t in g:
        k=int(np.searchsorted(K[:,0],t-300000,side='right'))-1;q=int(np.searchsorted(B[:,0],t-300000,side='right'))-1
        if k<288 or t-K[k,0]>1.2e6: continue
        o.append((i,ch[k],mv[k],(B[q,4]/B[q-288,4]-1)*100,qv[k]))
    return o
if __name__=='__main__':
    with mp.Pool(3) as P: o=[x for z in P.map(f,[(s,list(zip(g.index,g.t))) for s,g in T.groupby('symbol')]) for x in z]
    T=T.join(pd.DataFrame(o,columns=['i','ch','mv','btc','qv']).set_index('i'),how='inner');T['rs']=T.ch-T.btc;T['day']=(T.t//864e5).astype(int);T.to_pickle('live_long.pkl')
    T['fill']=T.rebased_be_at_fill_pct-.07
    print(len(T),'with fill',T.fill.notna().sum())
    for n,m in {'all':T.rs>-999,'mover':T.mv>0,'not mover':T.mv==0,'rs>15':T.rs>15,'rs<=15':T.rs<=15,'rs>30':T.rs>30,'move 15-30':T.ch.between(15,30),'move 5-15':T.ch.between(5,15),'move<5':T.ch<5}.items():
        q=T[m];print(f'{n:12s} n {len(q):5d}  book net %+.2f [%+.2f,%+.2f]'%ci(q.net_pct,q.day),' at fill n',q.fill.notna().sum(),'%+.2f [%+.2f,%+.2f]'%ci(q.fill,q.day),q.groupby(q.entry_iso.str[:7]).net_pct.mean().round(2).to_dict())
