import h
from h import *
T=pd.read_csv('../ops/trades.csv');T['t']=pd.to_datetime(T.entry_iso,format='ISO8601').astype('int64')
T['t']=T.t//(10**6 if T.t.iloc[0]>1e17 else 10**3 if T.t.iloc[0]>1e14 else 1)
T=T[(T.t>=ms('2026-11')+864e5)&(T.t<ms('2026-12'))];T['day']=(T.t//864e5).astype(int)
SD=T.groupby('symbol').day.agg(set).to_dict()
h.samp=lambda s,day:day in SD.get(s,())
def go(s):
    h.U['2026-11']=list(set(h.U['2026-11'])|{s}) if (T[T.symbol==s].setup.isin(['MOVER_TREND_PULLBACK','MOVER_AVWAP_SCALP','BREAKDOWN_SHORT','VOLUME_SURGE_BREAKOUT'])==False).any() else h.U['2026-11']
    return work((s,['2026-11'],0))[0]
if __name__=='__main__':
    print(len(T),len(SD))
    with mp.Pool(4) as P: r=[x for z in P.imap_unordered(go,list(SD),chunksize=1) for x in z]
    d=pd.DataFrame(r,columns=COL);d.to_pickle('val.pkl')
    ix={k:np.sort(g.t.to_numpy()) for k,g in d.groupby(['sym','setup','side'])};have=set(d.sym)
    rows=[]
    for r in T.itertuples():
        if r.symbol not in have: continue
        a=ix.get((r.symbol,r.setup,1 if r.direction=='LONG' else -1));
        rows.append((r.setup,r.direction,a is not None and np.abs(a-r.t).min()<=15*60000,a is not None and np.abs(a-r.t).min()<=60*60000))
    x=pd.DataFrame(rows,columns=['s','d','m15','m60']);print(x.groupby(['s','d']).agg(n=('m15','size'),m15=('m15','mean'),m60=('m60','mean')).round(2))
