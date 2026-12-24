from h import *
import sys,time
if __name__=='__main__':
    J=jobs();a,b=int(sys.argv[1]),int(sys.argv[2]);J=J[a:b];t=time.time();R=[];T=collections.Counter()
    with mp.Pool(4) as P:
        for k,(r,c) in enumerate(P.imap_unordered(work,J)):
            R+=r;T=c if sum(c.values())>sum(T.values()) else T
            if k%100==99: print(k+1,len(J),len(R),round(time.time()-t),flush=True)
    pd.DataFrame(R,columns=COL).to_pickle(f'sig_{a}.pkl');print('done',len(R),T,time.time()-t)
