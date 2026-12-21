import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re, os, urllib.request, glob, concurrent.futures as cf, posixpath
RAW=os.path.join(ROOT,".cache","raw"); ASSETS=os.path.join(ROOT,".cache","assets")
FC="https://framerusercontent.com"
URLRE=re.compile(r'https://framerusercontent\.com(/[A-Za-z0-9_\-./%@]+)')
REL=re.compile(r'''["'`](\.{1,2}/[^"'`\s]+?\.(?:mjs|js|json|css|framercms|wasm))["'`]''')
seen=set(); todo=set()
for f in glob.glob(RAW+'/*'):
    if f.endswith('.json'): continue
    for m in URLRE.finditer(open(f,errors='ignore').read()): todo.add(m.group(1))
def dl(p):
    if p.endswith("/") or os.path.isdir(ASSETS+p): return p,b""
    out=ASSETS+p
    if os.path.exists(out): return p, open(out,'rb').read() if p.endswith(('.mjs','.js','.css','.json')) or '.framercms' in p else b''
    os.makedirs(os.path.dirname(out),exist_ok=True)
    try:
        b=urllib.request.urlopen(urllib.request.Request(FC+p,headers={"User-Agent":"Mozilla/5.0"}),timeout=60).read()
    except Exception as e:
        print('FAIL',p,e); return p,b''
    open(out,'wb').write(b)
    return p, b if p.endswith(('.mjs','.js','.css','.json')) or '.framercms' in p else b''
fails=0
while todo:
    batch=[p for p in todo if p not in seen]; todo=set()
    seen.update(batch)
    with cf.ThreadPoolExecutor(16) as ex:
        for p,b in ex.map(dl,batch):
            if not b: continue
            t=b.decode('utf-8','ignore')
            for m in URLRE.finditer(t):
                if m.group(1) not in seen: todo.add(m.group(1))
            for m in REL.finditer(t):
                q=posixpath.normpath(posixpath.join(posixpath.dirname(p),m.group(1)))
                if q not in seen: todo.add(q)
                if q.startswith('/modules/') and q.endswith('.framercms'):
                    c=q.replace('/modules/','/cms/',1)
                    if c not in seen: todo.add(c)
    print('round',len(batch))
print('total',len(seen))
