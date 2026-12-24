import sys,os;sys.path.insert(0,'.')
import zlib,pickle,datetime as D,concurrent.futures as cf
sys.path.insert(0,'../far');from dl import get
U,_,X=pickle.load(open('uni.pkl','rb'));os.makedirs('../far/d1',exist_ok=True);NS=6
def g(a):
    s,d=a;p=f'../far/d1/{s}-{d}.zip'
    if os.path.exists(p):return 1
    x=D.date.fromordinal(D.date(1970,1,1).toordinal()+d)
    b=get(f'https://data.binance.vision/data/futures/um/daily/klines/{s}/1m/{s}-1m-{x}.zip')
    if b is None:return 0
    open(p,'wb').write(b);return 1
J=[]
for m in U:
    y,q=map(int,m.split('-'));a=D.date(y,q,1).toordinal()-719163;b=D.date(y+q//12,q%12+1,1).toordinal()-719163
    J+=[(s,d) for s in U[m] for d in range(a,b) if (d+zlib.crc32(s.encode()))%NS==0]
print(len(J),flush=True)
with cf.ThreadPoolExecutor(48) as P: print(sum(P.map(g,J)),flush=True)
