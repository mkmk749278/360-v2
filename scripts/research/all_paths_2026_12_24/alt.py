from apan import *
from uni import rd1
if __name__=='__main__':
    S0=sorted({s for m in U for s in U[m]});os.chdir('../far')
    with mp.Pool(4) as P: R=dict(P.map(rd1,S0,chunksize=20))
    fr={}
    for p in os.listdir('fr'):
        s,m=p[:-4].split('-',1);z=zipfile.ZipFile('fr/'+p);x=pd.read_csv(io.BytesIO(z.read(z.namelist()[0])));fr.setdefault(s,[]).append(pd.Series(x.iloc[:,-1].astype(float).to_numpy(),(x.iloc[:,0]//864e5).astype(int)))
    os.chdir('../ap')
    C=pd.DataFrame({s:pd.Series(K[:,3],(K[:,0]//864e5).astype(int)).groupby(level=0).last() for s,K in R.items() if len(K)});V=pd.DataFrame({s:pd.Series(K[:,4],(K[:,0]//864e5).astype(int)).groupby(level=0).last() for s,K in R.items() if len(K)})
    FR=pd.DataFrame({s:pd.concat(v).groupby(level=0).sum() for s,v in fr.items()}).reindex(index=C.index,columns=C.columns)*100
    r=C.pct_change(fill_method=None)*100;f7=(C.shift(-7)/C-1)*100;pay=FR.shift(-1).rolling(7,min_periods=1).sum().shift(-6)  # funding paid by longs over the hold
    age=C.notna().cumsum()
    sig={'mom7':C/C.shift(7)-1,'mom28':C/C.shift(28)-1,'funding low':-FR.rolling(7,min_periods=5).mean(),'calm':-r.rolling(28,min_periods=20).std(),'turnover jump':V.rolling(7).mean()/V.rolling(28).mean(),'old coin':age.where(age<90).notna().map(lambda b:-1. if b else 1.)}
    tr=np.sign(C/C.rolling(50).mean()-1)
    un=pd.DataFrame(False,C.index,C.columns)
    for m in U: un.loc[int(ms(m)//864e5):int(nxt(m)//864e5)-1,[s for s in U[m] if s in C]]=True
    out=[]
    net=lambda sd:(sd*f7-sd*pay.fillna(0)-.14).clip(-100,100)
    L,Sx=net(1).where(un),net(-1).where(un);days=[d for d in C.index if d>=ms('2024-01')//864e5 and d<=C.index.max()-7]
    def rep(n,s):
        s=s.reindex(days).dropna();y=pd.to_datetime(s.index.to_numpy()*864e5,unit='ms').year
        def bl(x):  # weekly block bootstrap (overlap)
            x=x.to_numpy();b=14;k=len(x)//b;x=x[:k*b].reshape(k,b).mean(1);i=rng.integers(0,k,(3000,k));q=np.percentile(x[i].mean(1),[2.5,97.5]);return '%+.2f [%+.2f,%+.2f]'%(x.mean(),*q)
        out.append((n,bl(s[y<2026]),*(round(s[y==q].mean(),2) for q in(2024,2025)),bl(s[y==2026])))
    rep('universe long',L.mean(axis=1));rep('universe short',Sx.mean(axis=1))
    for n,x in sig.items():
        x=x.where(un&f7.notna())
        if n=='old coin': hi,lo=x>0,x<0
        else: k=x.rank(axis=1,pct=True);hi,lo=k>.8,k<=.2
        a=L.where(hi).mean(axis=1);b=Sx.where(lo).mean(axis=1);rep(n+': long top',a);rep(n+': short bottom',b);rep(n+': both',(a+b)/2)
        rep(n+': REVERSE both',(Sx.where(hi).mean(axis=1)+L.where(lo).mean(axis=1))/2)
    t=tr.where(un);rep('trend50 all coins',L.where(t>0).fillna(Sx.where(t<0)).mean(axis=1))
    for c in('BTCUSDT','ETHUSDT'): rep('trend50 '+c,(L.where(t>0).fillna(Sx.where(t<0)))[c])
    print(pd.DataFrame(out,columns=['idea (net % per position-week)','2024-25','24','25','2026']).to_string())
