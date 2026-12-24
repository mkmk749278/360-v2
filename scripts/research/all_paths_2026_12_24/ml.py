from apan import *
from sklearn.ensemble import HistGradientBoostingRegressor as G
d=load('W.pkl').reset_index(drop=True);sg=d.side
f=pd.DataFrame({'side':sg,'set':d.setup.astype('category').cat.codes,'reg':d.regime.astype('category').cat.codes,'hr':(d.t//36e5%24),'mv':d.ch24*sg,'rs':d.ch24*sg-d.b24,'b4':d.b4,'b24':d.b24,'br':d.br,'ap':d.atr15/d.entry*100,'dS':d.dS,'dT':d.dT,'vol':np.log(d.vol),'conf':d.conf,'rsi':np.where(sg>0,d.rsi15,100-d.rsi15),'adx':d.adx1h,'e1':(d.e21h/d.e50h-1)*100*sg,'e4':(d.e21q/d.e50q-1)*100*sg,'x1':(d.entry/d.e21h-1)*100*sg,'x4':(d.entry/d.e21q-1)*100*sg,'core':d.core,'mover':d.mover}).astype(float)
q=pd.to_datetime(d.t,unit='ms').dt.to_period('Q').astype(str);Q_=sorted(q.unique())
for tgt in('eng','h24'):
    s=pd.Series(np.nan,index=d.index);y=d[tgt].clip(-10,10)
    for k in Q_[3:]:
        t0=d.t[q==k].min();tr=d.t<t0-3*864e5;m=G(max_iter=150,learning_rate=.05,min_samples_leaf=800,l2_regularization=10,random_state=0).fit(f[tr],y[tr]);s[q==k]=m.predict(f[q==k])
    o=d[s.notna()].assign(s=s);o['r']=o.groupby(q)['s'].rank(pct=True)
    print(tgt,'corr',np.corrcoef(o.s,o[tgt].clip(-10,10))[0,1].round(4))
    for n,m in(('bottom fifth',o.r<=.2),('all',o.r>0),('top fifth',o.r>.8),('top 5%',o.r>.95)):
        z=o[m];print(f'  {n:12s}',len(z),'%+.2f[%+.2f,%+.2f]'%ci(z[tgt],z.day),'2026 %+.2f[%+.2f,%+.2f]'%ci(z[tgt][z.yr==2026],z.day[z.yr==2026]),z.groupby('yr')[tgt].mean().round(2).to_dict(),'shorts %.2f'%(z.side<0).mean(),'vs other coin %+.2f'%(z[tgt]-z['o_'+tgt]).mean())
    z=o[o.r>.8];print('   top fifth by path',z.groupby(['setup','side'])[tgt].agg(['size','mean']).round(2).query('size>800').to_string())
x=d[(d.setup=='MOVER_TREND_PULLBACK')&(d.side==1)&(d.ch24-d.b24>15)]
for e in('h4','h24','h48','trail'): print('movers held',e,'%+.2f[%+.2f,%+.2f]'%ci(x[e],x.day),x.groupby('yr')[e].mean().round(2).to_dict(),'median',round(x[e].median(),2),'win',round((x[e]>0).mean(),2))
