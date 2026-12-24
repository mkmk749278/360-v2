import sys,os,io,pickle,zipfile,time,zlib,datetime as D,types,collections,multiprocessing as mp
os.environ.setdefault('LOG_LEVEL','ERROR')
sys.path.insert(0,'/home/user/360-v2');sys.path.insert(0,'../far')
import numpy as np,pandas as pd,logging
logging.disable(logging.CRITICAL)
import src.channels.scalp as S, src.signal_quality as Q, src.smc as smc, src.indicators as I
from src.detector import SMCDetector
from src.regime import *
import src.regime as RG
from src.pair_manager import classify_pair_tier
from src.level_book import Level
from src import entry_features as _ef, runtime_tunables as _rt
class _N:
    def __getattr__(s,k): return lambda *a,**k:None
S.log=_N()
for m in list(sys.modules.values()):
    if m and getattr(m,'__name__','').startswith('src.') and hasattr(m,'log'): m.log=_N()
_ef.capture=lambda **k:{};_ef.stamp=lambda *a,**k:None
_g=_rt.get;_rt.get=lambda k:True if k in('range_fade_live','mean_revert_live','mover_trend_pullback_live','mover_avwap_scalp_live') else _g(k)
S.SR_FLIP_LONG_ENABLED=True
for n in dir(S):
    if 'RANGE_FADE_CONTEXT_GATE' in n: setattr(S,n,False)
F='../far/'
AL=[f'{y}-{m:02d}' for y in(2023,2024,2025,2026) for m in range(1,13)];AL=AL[8:-1]
ms=lambda m:int(D.datetime.strptime(m+'+0000','%Y-%m%z').timestamp()*1000)
nxt=lambda m:ms(AL[AL.index(m)+1]) if AL.index(m)+1<len(AL) else ms('2026-12')
def rd(s,tf,months):
    o=[]
    for m in months:
        p=f'{F}m/{s}-{tf}-{m}.zip'
        if os.path.exists(p):
            z=zipfile.ZipFile(p);b=z.read(z.namelist()[0])
            o.append(pd.read_csv(io.BytesIO(b),header=0 if b[:4]==b'open' else None,usecols=[0,1,2,3,4,5,7,9]).to_numpy(float))
    if not o: return np.zeros((0,8))
    K=np.concatenate(o);_,u=np.unique(K[:,0],return_index=True);return K[u]
def res(K,m):
    q=m*60000;b=(K[:,0]//q).astype(np.int64);i=np.flatnonzero(np.r_[True,b[1:]!=b[:-1]]);e=np.r_[i[1:],len(K)]
    return np.c_[b[i]*q,K[i,1],np.maximum.reduceat(K[:,2],i),np.minimum.reduceat(K[:,3],i),K[e-1,4],*[np.add.reduceat(K[:,j],i) for j in(5,6,7)]]
class Lazy(dict):
    "indicator dict; volume profile computed on demand on the engine's window"
    def get(s,k,d=None):
        if k in('volume_poc','volume_vah','volume_val') and not dict.__contains__(s,'volume_poc'):
            v=I.volume_profile(s['_c'],s['_v']);s['volume_poc'],s['volume_vah'],s['volume_val']=v['poc'],v['vah'],v['val']
        return dict.get(s,k,d)
def full(K):
    o,h,l,c,v=K[:,1],K[:,2],K[:,3],K[:,4],K[:,5];n=len(c);r={}
    for p in(9,21,50,200): r[f'ema{p}']=I.ema(c,p) if n>=p else np.full(n,np.nan)
    r['adx']=I.adx(h,l,c,14);r['atr']=I.atr(h,l,c,14);r['rsi']=I.rsi(c,14);r['bbu'],r['bbm'],r['bbl']=I.bollinger_bands(c,20)
    r['mom']=I.momentum(c,3);r['mh']=I.macd(c)[2]
    return r
f=lambda x:None if x!=x else float(x)
def ind(r,K,z):
    if z<21: return {}
    k=z-1;d=Lazy(ema9_last=f(r['ema9'][k]),ema21_last=f(r['ema21'][k]),ema21_prev=f(r['ema21'][k-1]),adx_last=f(r['adx'][k]),atr_last=f(r['atr'][k]),rsi_last=f(r['rsi'][k]),rsi_prev=f(r['rsi'][k-1]),
     bb_upper_last=f(r['bbu'][k]),bb_mid_last=f(r['bbm'][k]),bb_lower_last=f(r['bbl'][k]),momentum_last=f(r['mom'][k]),momentum_array=r['mom'][max(3,k-30):z].tolist(),macd_histogram_last=f(r['mh'][k]),macd_histogram_prev=f(r['mh'][k-1]))
    if z>=50: d['ema50_last'],d['ema50_prev']=f(r['ema50'][k]),f(r['ema50'][k-1])
    if z>=200: d['ema200_last'],d['ema200_prev']=f(r['ema200'][k]),f(r['ema200'][k-1])
    d['_c']=K[max(0,z-500):z,4];d['_v']=K[max(0,z-500):z,5];return d
def cd(K,z,n=300):
    a=max(0,z-n);Y=K[a:z].T.tolist();return dict(open=Y[1],high=Y[2],low=Y[3],close=Y[4],volume=Y[5],open_time=Y[0])
U,MV,X=pickle.load(open('uni.pkl','rb'))
MOVE='volume_surge_breakout breakdown_short mover_trend_pullback mover_avwap_scalp'.split()
CORE=MOVE+'standard trend_pullback liquidation_reversal opening_range_breakout sr_flip_retest funding_extreme quiet_compression_break divergence_continuation post_displacement_continuation failed_auction_reclaim ma_cross_trend_shift mean_revert range_fade'.split()
NS=6
samp=lambda s,day:(day+zlib.crc32(s.encode()))%NS==0
_c=os.getcwd();os.chdir(F)
import build as B
os.chdir(_c)
TT=collections.Counter()
def work(a):
    s,months,maxd=a;rows=[];ch=S.ScalpChannel();sd=SMCDetector();nd=0
    K1d=rd(s,'1d',AL)
    for m in months:
        core=s in U.get(m,[]);i=AL.index(m);K=rd(s,'5m',AL[max(0,i-1):i+1])
        if len(K)<2500: continue
        X={'5m':K,'15m':res(K,15),'1h':res(K,60),'4h':res(K,240)};MN={'5m':5,'15m':15,'1h':60,'4h':240}
        h4=rd(s,'4h',AL[max(0,i-3):i+1])
        if len(h4)>len(X['4h']): X['4h']=h4
        R={t:full(v) for t,v in X.items()}
        qv=pd.Series(K[:,6]).rolling(288).sum().to_numpy();ch24=np.r_[np.full(288,np.nan),K[288:,4]/K[:-288,4]-1]*100
        lead=((np.abs(ch24)>=15)&(qv>=5e6));mvr=pd.Series(lead).rolling(72,min_periods=1).max().to_numpy()>0
        dl=2*K[:,7]-K[:,5];cv5=np.cumsum(dl);X15=X['15m'];cv15=np.cumsum(2*X15[:,7]-X15[:,5])
        fr=None;p=f'{F}fr/{s}-{m}.zip'
        if os.path.exists(p):
            z=zipfile.ZipFile(p);fr=pd.read_csv(io.BytesIO(z.read(z.namelist()[0]))).to_numpy(object);fr=(fr[:,0].astype(float),fr[:,-1].astype(float))
        h1=X['1h']
        if core:
            w1=B.res(np.c_[K1d[:,0]-4*864e5,K1d[:,1:6],K1d[:,7]],7*864e5);w1[:,0]+=4*864e5
        for day in range(int(ms(m)//864e5),int(nxt(m)//864e5)):
            if not samp(s,day): continue
            j0,j1=np.searchsorted(K[:,0],[day*864e5-300000,(day+1)*864e5-300000])
            if j1-j0<250 or j0<600: continue
            if not core and not mvr[j0:j1].any(): continue
            nd+=1
            if maxd and nd>maxd: return rows,TT
            M1=None;p1=f'{F}d1/{s}-{day}.zip'
            if core and os.path.exists(p1):
                z=zipfile.ZipFile(p1);b=z.read(z.namelist()[0]);M1=pd.read_csv(io.BytesIO(b),header=0 if b[:4]==b'open' else None,usecols=[0,1,2,3,4,5]).to_numpy(float)
            rgd=RG.RegimeService();LVh=-1;LV=[]
            for j in range(j0-24,j1):
                now=K[j,0]+300000
                if j>=j0 and not core and not mvr[j]: continue
                z={t:int(np.searchsorted(X[t][:,0],now-MN[t]*60000,side='right')) for t in X}
                IN={t:ind(R[t],X[t],z[t]) for t in X};C={t:cd(X[t],z[t]) for t in X}
                vol=qv[j];prof=classify_pair_tier(s,volume_24h_usd=vol)
                rr=rgd.classify(IN['5m'],C['5m'],timeframe='5m',symbol=s,pair_tier=prof.tier)
                if j<j0: continue
                rc=rgd.build_regime_context(rr,C['5m'],IN['5m'],vwap=0.,symbol=s,pair_tier=prof.tier)
                C['1m']=C['5m'];IN['1m']=IN['5m'];mv=mvr[j];ev=CORE if core else MOVE
                sm={'pair_profile':prof,'regime_context':rc,'orderblocks':[],'fvg':[],'sweeps':[]}
                if core:
                    if M1 is not None:
                        y=int(np.searchsorted(M1[:,0],now-60000,side='right'))
                        if y>=21: C['1m']=cd(M1,y,60)
                    sm={**sd.detect(s,C if M1 is not None else {k:v for k,v in C.items() if k!='1m'},[],None,lookback=20,tolerance_pct=.15,smc_timeframes=('1m','5m','15m')).as_dict(),**{k:sm[k] for k in('pair_profile','regime_context')}}
                    C['1m']=C['1m'] if M1 is not None else C['5m']
                    if now//36e5!=LVh:
                        LVh=now//36e5;t0=LVh*36e5
                        cut=lambda X,d,n:X[max(0,(q:=int(np.searchsorted(X[:,0],t0-d,side='right')))-n):q]
                        g=lambda Y:np.c_[Y[:,:6],Y[:,7]] if Y.shape[1]==8 else Y
                        T={'1h':cut(g(h1),36e5,500),'4h':cut(g(X['4h']),4*36e5,500),'1d':cut(g(K1d),864e5,500),'1w':cut(w1,7*864e5,200)}
                        LV=[Level(price=p,type='support' if u else 'resistance',source_tf='1h',touches=t,score=sc,last_test_ts=t0/1000,is_round_number=bool(mk&32),source_tfs=[n for b,n in((1,'1h'),(2,'4h'),(4,'1d'),(8,'1w'),(16,'vp'),(32,'round')) if mk&b]) for p,u,sc,t,mk in B.levels(T,t0,0)] if len(T['1h'])>=50 else []
                    sm['level_book_levels']=LV;sm['cvd']=cv5[max(0,j-199):j+1].tolist();sm['cvd_15m']=cv15[max(0,z['15m']-200):z['15m']].tolist()
                    sm['orderblocks']=sm.get('orderblocks') or [];sm['recent_ticks']=[]
                    if fr is not None:
                        y=int(np.searchsorted(fr[0],now,side='right'));sm['funding_rate']=fr[1][y-1] if y else None
                ch._ma_cross_last_fire_ts.clear();ch._reset_generation_telemetry()
                for e in ev:
                    ch._active_generation_path=e
                    try: sg=getattr(ch,'_evaluate_'+e)(s,C,IN,sm,.005,vol,rr.regime.value)
                    except Exception as x: TT[e+':'+repr(x)[:90]]+=1;continue
                    if sg is None: continue
                    su=sg.setup_class;sc=Q.SetupClass(getattr(su,'value',su))
                    E=sg.entry;L=sg.direction.value=='LONG';sgn=1 if L else -1
                    try: rk=Q.build_risk_plan(sg,IN,C,sm,sc,.005,'360_SCALP')
                    except Exception as x: TT['risk:'+repr(x)[:90]]+=1;continue
                    sl,t1=rk.stop_loss,rk.tp1;d=abs(E-sl);mn=max(E*.008,float(getattr(sg,'atr_val',0) or 0))
                    if d<mn: t1=E+sgn*abs(E-t1)*mn/max(d,1e-12);sl=E-sgn*mn
                    rows.append((s,sc.value,now,sgn,E,sl,t1,bool(rk.passed),rk.reason if not rk.passed else '',core,bool(mv),rr.regime.value,float(sg.confidence),vol,ch24[j],getattr(sg,'entry_trigger','') or '',IN['15m'].get('atr_last') or np.nan,IN['1h'].get('ema21_last') or np.nan,IN['1h'].get('ema50_last') or np.nan,IN['4h'].get('ema21_last') or np.nan,IN['4h'].get('ema50_last') or np.nan,IN['15m'].get('rsi_last') or np.nan,IN['1h'].get('adx_last') or np.nan))
    return rows,TT
COL='sym setup t side entry sl tp1 ok why core mover regime conf vol ch24 trig atr15 e21h e50h e21q e50q rsi15 adx1h'.split()
def jobs(NM=4):
    by=collections.defaultdict(set)
    for m in U:
        for s in U[m]: by[s].add(m)
    for m in MV:
        for s in MV[m]: by[s].add(m)
    J=[]
    for s,v in by.items():
        v=sorted(v);J+=[(s,v[i:i+NM],0) for i in range(0,len(v),NM)]
    J.sort(key=lambda a:zlib.crc32(repr(a).encode()));return J
