import zipfile,os,pickle,sys,multiprocessing as mp,datetime as D
import numpy as np,numba as nb,pandas as pd
sys.path.insert(0,__import__('os').environ['ENGINE_REPO'])
from src.level_book import _round_number_levels
FULL=False
AL=['2025-07','2025-08','2025-09','2025-10','2025-11','2025-12']+[f'2026-{m:02d}' for m in range(1,12)]
U=pickle.load(open('U.pkl','rb'))
def rd(s,tf,ms):
    o=[]
    for m in ms:
        p=f'm/{s}-{tf}-{m}.zip'
        if os.path.exists(p):
            z=zipfile.ZipFile(p);n=z.namelist()[0];b=z.read(n);h=b[:4]==b'open'
            import io
            o.append(pd.read_csv(io.BytesIO(b),header=0 if h else None,usecols=[0,1,2,3,4,5,9]).to_numpy(float))
    return np.concatenate(o) if o else np.zeros((0,7))
ms=lambda m:int(D.datetime.strptime(m+'+0000','%Y-%m%z').timestamp()*1000)
def nxt(m): i=AL.index(m); return ms(AL[i+1]) if i+1<len(AL) else ms('2026-12')
W={'1h':1.,'4h':1.5,'1d':2.,'1w':2.5}
@nb.njit(cache=True)
def piv(h,l,o):
    n=len(h);H=[];L=[]
    for i in range(o,n-o):
        a=b=True
        for j in range(1,o+1):
            if h[i]<=h[i-j] or h[i]<=h[i+j]: a=False
            if l[i]>=l[i-j] or l[i]>=l[i+j]: b=False
        if a: H.append(i)
        if b: L.append(i)
    return H,L
@nb.njit(cache=True)
def touch(p,h,l):
    lo=p*.9985;hi=p*1.0015;c=0;k=-1
    for i in range(len(h)):
        if h[i]>=lo and l[i]<=hi: c+=1;k=i
    return c,k
@nb.njit(cache=True)
def vprof(h,l,v,n=200,B=50):
    h=h[-n:];l=l[-n:];v=v[-n:];a=l.min();b=h.max()
    if b<=a: return 0.,0.,0.
    w=(b-a)/B;x=np.zeros(B)
    for i in range(len(h)):
        i0=min(B-1,int((l[i]-a)/w));i1=min(B-1,int((h[i]-a)/w))
        for j in range(i0,i1+1): x[j]+=v[i]/(i1-i0+1)
    k=int(np.argmax(x));lo=hi=k;s=x[k];T=x.sum()*.7
    while s<T and (lo>0 or hi<B-1):
        d=x[lo-1] if lo>0 else -1.;u=x[hi+1] if hi<B-1 else -1.
        if u>=d: hi+=1;s+=u
        else: lo-=1;s+=d
    return a+(k+.5)*w,a+(hi+1)*w,a+lo*w
def agew(t,now):
    if t<0: return .1
    a=now-t; return 1. if a<=864e5 else .5 if a<=7*864e5 else .25 if a<=30*864e5 else .1
def levels(T,now,ref):
    raw=[]  # price,sup?,w,touch,last,mask
    bit={'1h':1,'4h':2,'1d':4,'1w':8,'vp':16,'rn':32}
    for tf,K in T.items():
        if len(K)<20: continue
        h,l=K[:,2],K[:,3];o={'1w':2,'1d':3,'4h':4}.get(tf,5)
        H,L=piv(h,l,o)
        for ix,arr,sp in((H,h,0),(L,l,1)):
            for i in ix:
                c,k=touch(arr[i],h,l);raw.append((arr[i],sp,W[tf],max(1,c),K[k,0] if k>=0 else -1,bit[tf]))
    h1=T['1h']
    if len(h1)>=30:
        for K in(h1,T['1d']):
            if len(K)<30: continue
            poc,vah,val=vprof(K[:,2],K[:,3],K[:,5])
            for p,sp in((poc,1),(vah,0),(val,1)):
                if p>0:
                    c,k=touch(p,h1[:,2],h1[:,3]);raw.append((p,sp,1.8,max(1,c),h1[k,0] if k>=0 else -1,16))
    if len(h1):
        ref=h1[-1,4]
        for p in _round_number_levels(ref):
            c,k=touch(p,h1[:,2],h1[:,3]);raw.append((p,1 if p<=ref else 0,1.5,max(1,c),h1[k,0] if k>=0 else -1,32))
    raw.sort(); out=[];g=[]
    def fl(g):
        t=sum(x[3] for x in g);p=sum(x[0]*x[3] for x in g)/t;ns=sum(x[1] for x in g);m=0
        for x in g:m|=x[5]
        w=max(x[2] for x in g);la=max(x[4] for x in g)
        return (p,1 if ns>=len(g)-ns else 0,(10+5*min(t,SC))*w*agew(la,now)+(5 if m&32 else 0),t,m)
    for r in raw:
        if g and r[0]-g[-1][0]>g[-1][0]*.003: out.append(fl(g));g=[]
        g.append(r)
    if g: out.append(fl(g))
    out.sort(key=lambda x:-x[2]); out=out[:60] if not FULL else out
    return [x for x in out if bin(x[4]).count('1')>=2 or x[4]&16] if not FULL else out
SC=6
def ema(x,n): return pd.Series(x).ewm(span=n,adjust=False).mean().to_numpy()
def res(K,ms_):
    b=(K[:,0]//ms_).astype(np.int64);i=np.flatnonzero(np.r_[True,b[1:]!=b[:-1]])
    e=np.r_[i[1:],len(K)]
    return np.c_[b[i]*ms_,K[i,1],np.maximum.reduceat(K[:,2],i),np.minimum.reduceat(K[:,3],i),K[e-1,4],np.add.reduceat(K[:,5],i),np.add.reduceat(K[:,6],i)]
@nb.njit(cache=True)
def trend(c,f,s):
    o=np.zeros(len(c))
    for i in range(len(c)): o[i]=1 if f[i]>s[i] and c[i]>f[i] else -1 if f[i]<s[i] and c[i]<f[i] else 0
    return o
def det(K,tfm,LV,hrs,atr,vm,rows,ex,t0,t1,sid,tfid):
    """K bars of tfm minutes. LV per hour list of levels. one event per (side,level,probe)"""
    n=len(K);O,H,L,C,V,TB=[K[:,i] for i in range(1,7)];h24=int(1440/tfm);last={}
    for i in range(max(3*h24,60),n-1):
        now=K[i,0]+tfm*60000
        if now<t0 or now>=t1: continue
        lv=LV.get(int(now//36e5)); a=atr[i]
        if not lv or not a>0: continue
        lo8=L[i-7:i].min();hi8=H[i-7:i].max();c=C[i];rk=[0,0]
        for (p,sp,sc,t,m) in lv:
            side=1 if sp else -1; rk[sp]+=1; r=rk[sp]
            # engine: support->long, resistance->short
            if side==1:
                if not(lo8<p and c-p>=.25*a): continue
            else:
                if not(hi8>p and p-c>=.25*a): continue
            for k in range(1,8):
                j=i-k
                if side==1: hit=L[j]<p and C[j]>=p*.999; w=L[j]; tail=p-w
                else: hit=H[j]>p and C[j]<=p*1.001; w=H[j]; tail=w-p
                if hit: break
            if not hit or tail<.5*a: continue
            key=(side,round(p,10)); jt=K[j,0]
            if last.get(key,0)>=jt: continue
            last[key]=K[i,0]
            pre=slice(j-h24,j);pre3=slice(j-3*h24,j)
            e24=(w<=L[pre].min()) if side==1 else (w>=H[pre].max())
            e72=(w<=L[pre3].min()) if side==1 else (w>=H[pre3].max())
            # level nearest the 24h extreme before the probe (true prior low)
            rows.append((sid,tfid,K[i,0]+tfm*60000,side,p,r,sc,t,m,k,tail/a,tail/p*100,abs(c-p)/a,a/c*100,
              V[j]/vm[j] if vm[j]>0 else np.nan,(2*TB[j]/V[j]-1)*side if V[j]>0 else np.nan,(2*TB[i]/V[i]-1)*side if V[i]>0 else np.nan,e24,e72,w,c)+ex(now,side))
def work(s):
    mo=[m for m in U if s in U[m]]; K1d=rd(s,'1d',AL)
    if len(K1d)<30: return []
    dw=((K1d[:,0]//864e5+4)%7); we=(dw==0)|(dw==6)
    q=K1d[:,5]*K1d[:,4]
    if we.sum()>5 and np.median(q[we][-20:])<.3*np.median(q[~we][-50:]): return ('X',s)
    rows=[]
    for m in mo:
        i=AL.index(m);K=rd(s,'5m',AL[i-1:i+1]);h1=rd(s,'1h',AL[i-1:i+1]);h4=rd(s,'4h',AL[max(0,i-3):i+1])
        if len(K)<2000 or len(h1)<100: continue
        t0,t1=ms(m),nxt(m);w1=res(np.c_[K1d[:,0]-4*864e5,K1d[:,1:]],7*864e5);w1[:,0]+=4*864e5
        LV={}
        for hr in range(int(t0//36e5),int(t1//36e5)):
            now=hr*36e5; cut=lambda X,d,n:X[max(0,(z:=int(np.searchsorted(X[:,0],now-d,side='right')))-n):z]
            T={'1h':cut(h1,36e5,500),'4h':cut(h4,4*36e5,500),'1d':cut(K1d,864e5,500),'1w':cut(w1,7*864e5,200)}
            if len(T['1h'])<50: continue
            LV[hr]=levels(T,now,0)
        f1,s1=ema(h1[:,4],9),ema(h1[:,4],21);tr1=trend(h1[:,4],f1,s1);tr4=trend(h4[:,4],ema(h4[:,4],9),ema(h4[:,4],21))
        c1=h1[:,4];d1=np.abs(np.diff(c1,prepend=c1[0]));er=np.r_[np.full(24,np.nan),np.abs(c1[24:]-c1[:-24])/np.maximum(pd.Series(d1).rolling(24).sum().to_numpy()[24:],1e-12)]
        def ex(now,sd):
            a=int(np.searchsorted(h1[:,0],now-36e5,side='right'))-1;b=int(np.searchsorted(h4[:,0],now-4*36e5,side='right'))-1
            return (tr1[a]*sd if a>=0 else 0,tr4[b]*sd if b>=0 else 0,er[a] if a>=0 else np.nan,(c1[a]/c1[a-24]-1)*100*sd if a>=24 else np.nan)
        for tfm,tid in((5,5),(15,15),(60,60)):
            X=K if tfm==5 else res(K,tfm*60000);pc=np.r_[X[0,4],X[:-1,4]]
            tr=np.maximum(X[:,2],pc)-np.minimum(X[:,3],pc);atr=pd.Series(tr).ewm(alpha=1/14,adjust=False).mean().to_numpy()
            vm=pd.Series(X[:,5]).rolling(48).mean().shift(1).to_numpy()
            det(X,tfm,LV,None,atr,vm,rows,ex,t0,t1,s,tid)
    return rows
COL='sym tf t side level rank score touches mask off tail_atr tail_pct recl_atr atr_pct vol_r tb_probe tb_conf e24 e72 wick close tr1 tr4 er ret24'.split()
if __name__=='__main__':
    S=sorted({s for m in U for s in U[m]})
    if len(sys.argv)>1: S=sys.argv[1:]
    with mp.Pool(4) as P: R=P.map(work,S,chunksize=1)
    print('excluded',[r[1] for r in R if r and r[0]=='X'])
    d=pd.DataFrame([x for r in R if not(r and r[0]=='X') for x in r],columns=COL);print(d.shape,d.groupby(['tf','side']).size())
    d.to_pickle('ev.pkl' if len(sys.argv)==1 else 'ev_t.pkl')
