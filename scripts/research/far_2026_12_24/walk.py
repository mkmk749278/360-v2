import build as b,numpy as np,pandas as pd,numba as nb,multiprocessing as mp
FEE=.07
@nb.njit(cache=True)
def wk(O,H,L,C,i0,sg,E,S,T,be,N=576):
    st=S;arm=False;n=min(len(O),i0+N);a=min(abs(E-S),.5*abs(T-E))
    for i in range(i0,n):
        ad=L[i] if sg>0 else H[i];fv=H[i] if sg>0 else L[i]
        if (ad-st)*sg<=0:
            x=st if (O[i]-st)*sg>0 else O[i]
            return sg*(x/E-1)*100-.07,(2 if arm else 0),i-i0
        if (fv-T)*sg>=0: return sg*(T/E-1)*100-.07,1,i-i0
        if be and not arm and (fv-E)*sg>=a: arm=True;st=E*(1-sg*.0015)
    return sg*(C[n-1]/E-1)*100-.07,3,n-i0
MM=[(1,0),(1.5,0),(2,0),(3,0),(2,1),(1,1)]
def job(a):
    s,d=a;al=b.AL;mo=sorted({pd.Timestamp(t-1,unit='ms').strftime('%Y-%m') for t in d.t});out=[]
    mo=sorted({al[min(len(al)-1,al.index(m)+k)] for m in mo for k in(-1,0,1)})
    K=b.rd(s,'5m',mo);_,u=np.unique(K[:,0],return_index=True);K=K[u];T0,O,H,L,C=[K[:,i].copy() for i in range(5)]
    for r in d.itertuples():
        i=int(np.searchsorted(T0,r.t));o=[np.nan]*22
        if i<len(T0)-300 and T0[i]==r.t:
            sg=r.side;E=O[i];at=r.atr_pct/100*r.close
            f=lambda E:(min if sg>0 else max)(r.wick-sg*.3*at,E-sg*max(.008*E,at))
            S=f(E);R=abs(E-S);o[0]=R/E*100
            for k,h in enumerate((12,48,144,288)): o[1+k]=sg*(C[i+h-1]/E-1)*100
            for k,(m,be) in enumerate(MM): o[5+k]=wk(O,H,L,C,i,sg,E,S,E+sg*m*R,be)[0]
            q=wk(O,H,L,C,i,sg,E,S,E+sg*2*R,0);o[11],o[12]=q[1],q[2]
            # H8 limit at level, 12 bars
            P=r.level
            for j in range(i,i+12):
                if (L[j]<=P if sg>0 else H[j]>=P):
                    e=P if (O[j]-P)*sg>0 else O[j]
                    S2=f(e);R2=abs(e-S2)
                    # same bar may also stop: walk starts at the fill bar, conservative, target not allowed there
                    for k,m in enumerate((1,1.5,2,3)): 
                        T=e+sg*m*R2
                        if (L[j]-S2)*sg<=0 if sg>0 else (H[j]-S2)*sg<=0: v=sg*(S2/e-1)*100-.07
                        else: v=wk(O,H,L,C,j+1,sg,e,S2,T,0)[0]
                        o[13+k]=v
                    o[17]=R2/e*100;break
            w=slice(i,i+288); o[18]=((H[w].max() if sg>0 else L[w].min())/E-1)*100*sg;o[19]=((L[w].min() if sg>0 else H[w].max())/E-1)*100*sg
        out.append(o)
    return pd.DataFrame(out,index=d.index,columns=['risk','f1','f4','f12','f24','m1','m15','m2','m3','m2be','m1be','oc','bars','l1','l15','l2','l3','lrisk','mfe','mae','_a','_b'])
if __name__=='__main__':
    d=pd.read_pickle('ev.pkl')
    with mp.Pool(4) as P: R=P.map(job,[(s,g) for s,g in d.groupby('sym')],chunksize=4)
    d=d.join(pd.concat(R))
    K=b.rd('BTCUSDT','5m',b.AL[5:]);T=K[:,0];C=K[:,4];O=K[:,1]
    i=np.searchsorted(T,d.t.to_numpy());i=np.clip(i,288,len(T)-289);sg=d.side.to_numpy()
    d['btc4']=(C[i-1]/C[i-49]-1)*100*sg;d['btc24']=(C[i-1]/C[i-288]-1)*100*sg
    for n,h in(('f4',48),('f24',288)): d['x'+n]=d[n]-(C[i+h-1]/O[i]-1)*100*sg
    d.to_pickle('w.pkl');print(d.shape,d.m2.notna().mean())
