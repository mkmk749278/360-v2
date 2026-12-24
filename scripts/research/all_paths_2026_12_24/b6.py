from h import *
d=pd.read_pickle('mv2.pkl');q=d[d.side==1]
for s in ['SOLUSDT','DOGEUSDT','WIFUSDT','ENAUSDT','SUIUSDT','AVAXUSDT']:
    z=q[q.sym==s];print(s,len(z),z.m5.mean().round(3),z.groupby(z.t//300000%3).m5.mean().round(3).to_dict())
z=q.groupby('sym').m5.agg(['size','mean']);z=z[z['size']>60];print(z['mean'].describe().round(3).to_dict())
print(q.groupby(q.t//300000%3).m5.agg(['size','mean','median']).round(3))
q=q.assign(y=pd.to_datetime(q.t,unit='ms').dt.to_period('Q'));print(q.groupby('y').m5.agg(['mean','median']).round(3).T)
# inspect raw sample: entry in the signal vs the close of last closed bar vs next open
z=q[q.sym=='SOLUSDT'].head(6)
K=rd('SOLUSDT','5m',AL[3:])
for r in z.itertuples():
    k=int(np.searchsorted(K[:,0],r.t));print(pd.Timestamp(r.t,unit='ms'),'entry',r.entry,'prev close',K[k-1,4],'open',K[k,1],'close',K[k,4],r.trig,'15m closes',res(K[k-9:k+3],15)[:,4])
