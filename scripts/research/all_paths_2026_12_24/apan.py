import sys;from h import *;from apwalk import EX
pd.set_option('display.width',220,'display.max_rows',500)
rng=np.random.default_rng(1)
def ci(x,day,B=1000):
    g=pd.DataFrame({'x':x,'d':day}).dropna().groupby('d').x.agg(['sum','count']);a,b=g['sum'].to_numpy(),g['count'].to_numpy()
    if len(a)<10: return (np.nan,)*3
    i=rng.integers(0,len(a),(B,len(a)));v=a[i].sum(1)/b[i].sum(1);return a.sum()/b.sum(),*np.percentile(v,[2.5,97.5])
def load(p='w.pkl'):
    d=pd.read_pickle(p);d['day']=(d.t//864e5).astype(int);d['yr']=pd.to_datetime(d.t,unit='ms').dt.year;return d
