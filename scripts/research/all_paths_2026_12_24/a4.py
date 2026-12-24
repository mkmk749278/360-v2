from apan import *
x=pd.read_pickle('cells.pkl');print('pos both yrs',len(x),'pass dev',(x.lo>0).sum());p=x[x.lo>0]
print('dev passers: 2026 mean>0',round((p.t>0).mean(),2),'2026 net mean',p.t.mean().round(3),'dev net mean',p.net.mean().round(3))
print(p.groupby(['setup','side']).size().to_string())
c=['setup','side','filt','exit','n','net','lo','y24','y25','n26','t','tlo','thi','xs','xlo','tx','txlo']
print(p[(p.tlo>0)|((p.t>0)&(p.txlo>0))][c].round(2).to_string());print(p.sort_values('lo',ascending=False)[c].head(25).round(2).to_string())
d=load('W.pkl');d['q']=pd.to_datetime(d.t,unit='ms').dt.to_period('Q').astype(str)
q=d[(d.setup=='MOVER_TREND_PULLBACK')&(d.side==1)];q=q.assign(rs=q.ch24-q.b24)
for n,m in(('all',q.t>0),('mover',q.mover),('not mover',~q.mover),('rs>15',q.rs>15),('rs>30',q.rs>30)):
    z=q[m];print(n,len(z),'net %+.2f[%+.2f,%+.2f]'%ci(z.eng,z.day),'vs later %+.2f[%+.2f,%+.2f]'%ci(z.eng-z.c_eng,z.day),'vs other %+.2f[%+.2f,%+.2f]'%ci(z.eng-z.o_eng,z.day),{e:round(z[e].mean(),2) for e in EX[1:]})
print('live-match check: replay TP/SL',q.dT.median(),q.dS.median())
