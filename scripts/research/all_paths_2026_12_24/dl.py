import sys,pickle;sys.path.insert(0,'../far')
from dl import f,get
import concurrent.futures as cf,os
todo=pickle.load(open('../ap/todo.pkl','rb'))
with cf.ThreadPoolExecutor(48) as P: print('5m',sum(P.map(f,todo)),len(todo),flush=True)
U,MV,X=pickle.load(open('../ap/uni.pkl','rb'));os.makedirs('fr',exist_ok=True)
def g(a):
    s,m=a;p=f'fr/{s}-{m}.zip'
    if os.path.exists(p):return 1
    d=get(f'https://data.binance.vision/data/futures/um/monthly/fundingRate/{s}/{s}-fundingRate-{m}.zip')
    if d is None:return 0
    open(p,'wb').write(d);return 1
j=[(s,m) for m in U for s in U[m]]
with cf.ThreadPoolExecutor(48) as P: print('fr',sum(P.map(g,j)),len(j),flush=True)
