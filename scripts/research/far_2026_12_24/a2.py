from an import *
d=load();h=d[~d.disc];x=d[d.disc]
for tf in(5,15,60):
  for s in(1,-1):
    row(f'HOLD {tf}m {"L" if s>0 else "S"} all',h[(h.tf==tf)&(h.side==s)]); 
row('HOLD 5m S engine',h[(h.tf==5)&(h.side<0)&(h['rank']==1)]);row('HOLD 5m L engine',h[(h.tf==5)&(h.side>0)&(h['rank']==1)])
q=(d.tf==60)&(d.side<0)
for n,c in(('C1',d.e24),('C2',d.e72)):
    row('disc '+n,x[(q&c)[x.index]]);row('HOLD '+n,h[(q&c)[h.index]])
    g=d[q&c];print(g.groupby(pd.to_datetime(g.t,unit='ms').dt.strftime('%m')).m2.agg(['mean','median','count']).round(2).T.to_string());print('top5% share',g.m2.sort_values().tail(len(g)//20).sum(),g.m2.sum(),'risk med',g.risk.median(),'mae worst',g.mae.quantile(.05), 'worst',g.m2.min(),'n syms',g.sym.nunique())
    s=g.groupby('sym').m2.sum().sort_values();print(s.tail(5).round(0).to_dict(),s.head(5).round(0).to_dict())
# discovery->holdout stability of every cell
C=[]
for tf in(5,15,60):
  for s in(1,-1):
    for nm,f in(('e24',lambda g:g.e24),('e72',lambda g:g.e72),('off2',lambda g:g.off<=2),('off5',lambda g:g.off>=5),('v3',lambda g:g.vol_r>3),('v1',lambda g:g.vol_r<1),('er2',lambda g:g.er<.2),('er5',lambda g:g.er>.5),('t+',lambda g:g.tr4>0),('t-',lambda g:g.tr4<0),('b+',lambda g:g.btc24>1),('b-',lambda g:g.btc24<-1),('tail2',lambda g:g.tail_atr>2),('abs',lambda g:g.tb_probe<-.2),('r+',lambda g:g.ret24>5),('r-',lambda g:g.ret24<-5),('dw',lambda g:(g['mask']&12)>0)):
        a=x[(x.tf==tf)&(x.side==s)];b=h[(h.tf==tf)&(h.side==s)];a=a[f(a)];b=b[f(b)];C.append((tf,s,nm,a.m2.mean(),b.m2.mean(),len(b),ci(b,'m2')[0]))
C=pd.DataFrame(C,columns='tf side cell disc hold n lo'.split());r=C.rank();print('CELLCORR',np.corrcoef(r.disc,r.hold)[0,1],[ (t,round(np.corrcoef(C[C.tf==t].disc.rank(),C[C.tf==t].hold.rank())[0,1],2)) for t in(5,15,60)]);print(C[C.lo>0].to_string());print('both+',C[(C.disc>0)&(C.hold>0)].round(2).to_string())
