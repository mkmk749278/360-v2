from apan import *
import sys
d=load('W.pkl');sg=d.side
d['hr']=(d.t//36e5%24).astype(int);d['mv']=d.ch24*sg;d['rs']=d.mv-d.b24;d['ap']=d.atr15/d.entry*100;d['rx']=np.where(sg>0,d.rsi15,100-d.rsi15)
tq=lambda s:pd.qcut(s,3,labels=['lo','mid','hi'],duplicates='drop')
F={'btc4 with':d.b4>0,'btc4 against':d.b4<=0,'btc24 with':d.b24>0,'btc24 against':d.b24<=0,'btc24 strong with >2':d.b24>2,'btc24 strong against':d.b24<-2,
'1h with':(d.e21h-d.e50h)*sg>0,'1h against':(d.e21h-d.e50h)*sg<0,'4h with':(d.e21q-d.e50q)*sg>0,'4h against':(d.e21q-d.e50q)*sg<0,
'1h+4h with':((d.e21h-d.e50h)*sg>0)&((d.e21q-d.e50q)*sg>0),'1h+4h against':((d.e21h-d.e50h)*sg<0)&((d.e21q-d.e50q)*sg<0),
'move <0':d.mv<0,'move 0-5':d.mv.between(0,5),'move 5-15':d.mv.between(5,15),'move 15-30':d.mv.between(15,30),'move >30':d.mv>30,
'vol <50M':d.vol<5e7,'vol 50-200M':d.vol.between(5e7,2e8),'vol >200M':d.vol>2e8,'rs <-5':d.rs<-5,'rs -5..5':d.rs.between(-5,5),'rs 5-15':d.rs.between(5,15),'rs >15':d.rs>15,
'breadth <30':d.br<30,'breadth 30-70':d.br.between(30,70),'breadth >70':d.br>70,'rsi <45':d.rx<45,'rsi 45-60':d.rx.between(45,60),'rsi 60-70':d.rx.between(60,70),'rsi >70':d.rx>70,
'00-08':d.hr<8,'08-13':d.hr.between(8,12),'13-21':d.hr.between(13,20),'21-24':d.hr>=21,'core':d.core,'mover':d.mover,'mover only':~d.core}
for r in d.regime.unique(): F['reg '+r]=d.regime==r
for r in d.trig.unique():
    if r: F['trig '+r]=d.trig==r
G=d.groupby(['setup','side'])
for c in('ap','dS','conf'):
    z=G[c].transform(lambda s:s.rank(pct=True))
    for a,b,n in((0,1/3,'lo'),(1/3,2/3,'mid'),(2/3,1.01,'hi')): F[f'{c} {n}']=(z>a)&(z<=b)
dev=d.yr<2026;out=[];cells=0
for (s,k),g in G:
    for fn,m in F.items():
        q=g[m.loc[g.index]];a=q[q.yr<2026]
        if len(a)<200: continue
        for e in EX:
            cells+=1;v=a[e];mu=v.mean();y=a.groupby('yr')[e].mean()
            if mu<=0 or y.min()<=0: continue
            r=ci(v,a.day,400);x=ci(v-a['c_'+e],a.day,400)
            t=q[q.yr==2026];u=ci(t[e],t.day,400) if len(t)>30 else (np.nan,)*3;w=ci(t[e]-t['c_'+e],t.day,400) if len(t)>30 else (np.nan,)*3
            out.append((s,k,fn,e,len(a),*r,*x,round(y[2024],2),round(y[2025],2),len(t),*u,*w))
x=pd.DataFrame(out,columns='setup side filt exit n net lo hi xs xlo xhi y24 y25 n26 t tlo thi tx txlo txhi'.split());x.to_pickle('cells.pkl')
print('cells',cells,'positive both years',len(x),'pass CI',(x.lo>0).sum())
p=x[x.lo>0].sort_values('lo',ascending=False);print(p.round(2).to_string(max_rows=90));print('of passing: 2026 >0',(p.t>0).mean(),'2026 CI>0',(p.tlo>0).sum())
