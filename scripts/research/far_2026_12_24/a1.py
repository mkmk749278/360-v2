from an import *
d=load();x=d[d.disc];print('disc',len(x),'hold',len(d)-len(x))
for tf in(5,15,60):
  for sd in(1,-1):
    g=x[(x.tf==tf)&(x.side==sd)];N=f'{tf}m {"L" if sd>0 else "S"} '
    row(N+'all',g);row(N+'engine(rank1)',g[g['rank']==1])
    if 1:
        for nm,q in(('H2 e24',g.e24),('H2 e72',g.e72),('H2 interior',~g.e24),('H3 off<=2',g.off<=2),('H3 off>=5',g.off>=5),('H4 vol>3',g.vol_r>3),('H4 vol<1',g.vol_r<1),('H5 ER<.2',g.er<.2),('H5 ER>.5',g.er>.5),('H6 4h with',g.tr4>0),('H6 4h against',g.tr4<0),('H7 btc24 with',g.btc24>1),('H7 btc24 against',g.btc24<-1),('H10 tail>2',g.tail_atr>2),('H10 tail<1',g.tail_atr<1),('delta probe absorbed',g.tb_probe<-.2),('conf delta with',g.tb_conf>.1),('1d/1w level',(g['mask']&12)>0),('ret24 with>5',g.ret24>5),('ret24 against<-5',g.ret24<-5)): row('   '+nm,g[q])
