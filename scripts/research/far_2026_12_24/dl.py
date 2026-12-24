import re,os,subprocess,sys,concurrent.futures as cf,urllib.request as u,io,zipfile,pickle,collections
B='https://data.binance.vision/data/futures/um/monthly/klines'
S3='https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix=data/futures/um/monthly/klines/'
os.makedirs('m',exist_ok=True)
def get(url):
    for k in range(4):
        try: return u.urlopen(url,timeout=60).read()
        except u.HTTPError as e:
            if e.code==404: return None
        except Exception: pass
    return None
def f(a):
    s,tf,m=a; p=f'm/{s}-{tf}-{m}.zip'
    if os.path.exists(p): return 1
    d=get(f'{B}/{s}/{tf}/{s}-{tf}-{m}.zip')
    if d is None: return 0
    open(p,'wb').write(d); return 1
if __name__=='__main__':
    syms=[];mk=''
    while 1:
        t=(get(S3+(f'&marker={mk}' if mk else '')) or b'').decode()
        a=re.findall(r'klines/([A-Z0-9]+USDT)/</Prefix>',t); syms+=a
        n=re.search(r'<NextMarker>(.*?)<',t)
        if not n: break
        mk=n.group(1)
    print('symbols',len(syms)); open('syms.txt','w').write('\n'.join(syms))
    with cf.ThreadPoolExecutor(32) as P: r=list(P.map(f,[(s,'1d','2026-01') for s in syms]))
    print('1d jan',sum(r))
