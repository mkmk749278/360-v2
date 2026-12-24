import pandas as pd,numpy as np
def load(F='w.pkl'):
    d=pd.read_pickle(F);d=d[d.m2.notna()];d['day']=d.t//864e5;d['hr']=(d.t//36e5%24).astype(int)
    d=d.sort_values('rank').drop_duplicates(['sym','tf','side','t']).sort_values('t')
    # one trade per symbol+side+tf per hour
    k=d.groupby(['sym','tf','side']).t.diff();d=d[(k.isna())|(k>=36e5)]
    d['disc']=d.t<pd.Timestamp('2026-08-01').value//10**6
    return d
RNG=np.random.default_rng(1)
def ci(g,c,B=600):
    a=g[[c,'day']].dropna().groupby('day')[c].agg(['sum','count']).to_numpy()
    if len(a)<10: return (np.nan,)*2
    i=RNG.integers(0,len(a),(B,len(a)));s=a[i].sum(1);return tuple(np.percentile(s[:,0]/s[:,1],[2.5,97.5]))
def row(n,g,cs=('f4','f24','xf24','m1','m2','m3','m2be','l2')):
    o=f'{n:34s} n{len(g):6d} '+' '.join(f'{c}:{g[c].mean():+.2f}' for c in cs);a,b=ci(g,'m2');print(o,f'm2ci[{a:+.2f},{b:+.2f}] win2R {100*(g.oc==1).mean():.0f}%')
