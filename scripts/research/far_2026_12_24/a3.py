from an import *
d=load('w_old.pkl');d['y']=pd.to_datetime(d.t,unit='ms').dt.year
for y in(2024,2025):
    e=d[d.y==y]
    for tf in(5,60):
        for s in(1,-1): row(f'{y} {tf}m {"L" if s>0 else "S"}',e[(e.tf==tf)&(e.side==s)])
    q=e[(e.tf==60)&(e.side<0)];row(f'{y} C1',q[q.e24]);row(f'{y} C2',q[q.e72]);l=e[(e.tf==60)&(e.side>0)];row(f'{y} mirror long e24',l[l.e24])
g=d[(d.tf==60)&(d.side<0)&d.e24];p=pd.to_datetime(g.t,unit='ms').dt.to_period('Q');print(g.groupby(p).m2.agg(['count','mean']).round(2).T.to_string())
