import sys;from h import *
import numba as nb
@nb.njit(cache=True)
def wk(O,H,L,C,i0,sg,E,S,T,be,tr,N):
    st=S;arm=False;n=min(len(O),i0+N);a=min(abs(E-S),.5*abs(T-E)) if T>0 else abs(E-S);pk=E
    for i in range(i0,n):
        ad=L[i] if sg>0 else H[i];fv=H[i] if sg>0 else L[i]
        if (ad-st)*sg<=0:
            x=st if (O[i]-st)*sg>0 else O[i];return sg*(x/E-1)*100-.07,i-i0
        if T>0 and (fv-T)*sg>=0: return sg*(T/E-1)*100-.07,i-i0
        if be and not arm and (fv-E)*sg>=a:
            arm=True;b=E*(1-sg*.0)
            if (b-st)*sg>0: st=b
        if tr>0:
            if (fv-pk)*sg>0: pk=fv
            b=pk-sg*tr
            if (b-st)*sg>0: st=b
    return sg*(C[n-1]/E-1)*100-.07,n-i0
EX=['eng','be','r15','r2','r3','h4','h24','h48','trail']
def exits(A,i,sg,dS,dT,at):
    O,H,L,C=A;E=O[i];S=E*(1-sg*dS);T=E*(1+sg*dT);R=abs(E-S);q=lambda T,be=0,tr=0.,N=576:wk(O,H,L,C,i,sg,E,S,T,be,tr,N)
    e,b=q(T);return [e,q(T,1)[0],q(E+sg*1.5*R)[0],q(E+sg*2*R)[0],q(E+sg*3*R)[0],q(-1.,N=48)[0],q(-1.,N=288)[0],q(-1.)[0],q(-1.,tr=3*at)[0]],b
def series(s):
    K=rd(s,'5m',AL);return s,(K[:,0].astype(np.int64),*[K[:,j].copy() for j in(1,2,3,4)])
def job(a):
    s,d=a;_,(T0,*A)=series(s);O,H,L,C=A;rng=np.random.default_rng(zlib.crc32(s.encode()));out=[];busy={}
    for r in d.sort_values('t').itertuples():
        i=int(np.searchsorted(T0,r.t))
        if i>=len(T0)-3 or T0[i]!=r.t: continue
        k=(r.setup,r.side)
        if busy.get(k,0)>i: continue
        sg=r.side;dS=abs(r.entry-r.sl)/r.entry;dT=(r.tp1-r.entry)*sg/r.entry
        if not dT>0 or not dS>0: continue
        # fill at next open keeps levels: use fixed levels as engine, controls use distances
        E=O[i]
        if (r.tp1-E)*sg<=0 or (E-r.sl)*sg<=0: continue
        dS2=abs(E-r.sl)/E;dT2=abs(r.tp1-E)/E;at=r.atr15 if r.atr15==r.atr15 else dS*E
        x,b=exits(A,i,sg,dS2,dT2,at);busy[k]=i+max(b,2)+1
        cl=[];cx=[]
        for _ in range(6):
            j=i+int(rng.integers(288,8*288))
            if j<len(T0)-600 and T0[j]-T0[i]==(j-i)*300000:
                y,_b=exits(A,j,sg,dS2,dT2,at/E*O[j]);cl.append(y)
        w=lambda h:C[min(i+h-1,len(C)-1)]
        m=slice(i,min(i+576,len(O)));hi,lo=H[m].max(),L[m].min()
        out.append((r.Index,dS2*100,dT2*100,b,*x,*(np.mean(cl,0) if cl else [np.nan]*9),*(sg*(w(h)/E-1)*100 for h in(12,48,288)),((hi if sg>0 else lo)/E-1)*sg*100,((lo if sg>0 else hi)/E-1)*sg*100))
    return out
CC=['i','dS','dT','bars']+EX+['c_'+e for e in EX]+['f1','f4','f24','mfe','mae']
if __name__=='__main__':
    d=pd.read_pickle(sys.argv[1]);d=d[d.ok].reset_index(drop=True)
    with mp.Pool(4) as P: o=[x for z in P.imap_unordered(job,[(s,g) for s,g in d.groupby('sym')],chunksize=2) for x in z]
    w=pd.DataFrame(o,columns=CC).set_index('i');d=d.join(w,how='inner').sort_values('t').reset_index(drop=True);print(d.shape);d.to_pickle(sys.argv[2])
