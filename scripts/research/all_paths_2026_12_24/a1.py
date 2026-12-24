from apan import *
d=load('W.pkl');d=d[d.setup.map(d.setup.value_counts())>0]
def line(g):
    n=len(g);r=[n,g.day.nunique(),(g.eng>0).mean()*100,g.dS.median(),g.dT.median()]
    m,l,h=ci(g.eng,g.day);a,b,c=ci(g.eng-g.c_eng,g.day);p,q,s=ci(g.eng-g.o_eng,g.day);y=g.groupby('yr').eng.mean()
    return r+[f'{m:+.2f}[{l:+.2f},{h:+.2f}]',f'{a:+.2f}[{b:+.2f},{c:+.2f}]',f'{p:+.2f}[{q:+.2f},{s:+.2f}]']+[round(y.get(k,np.nan),2) for k in(2024,2025,2026)]+[round(g[e].mean(),2) for e in EX[1:]]
R={k:line(g) for k,g in d.groupby(['setup','side'])}
x=pd.DataFrame(R,index=['n','days','win','sl','tp','net','vs later','vs other coin','24','25','26']+EX[1:]).T;print(x.to_string())
