import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re, os, sys, json, shutil, glob
OLD="https://paulvillard.framer.website"
FC="https://framerusercontent.com/"
BASE=sys.argv[1].rstrip('/')          # ex: https://paulvillard77.github.io/Portfolio
OUT=sys.argv[2]
EMAIL="paul.villard77@gmail.com"
RAW=os.path.join(ROOT,".cache","raw"); ASSETS=os.path.join(ROOT,".cache","assets")
NEWFC=BASE+"/_fc/"
TEXT=('.mjs','.js','.css','.json','.svg','.html','.txt','.xml')
# 1. assets
dst=os.path.join(OUT,'_fc')
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(ASSETS,dst)
for f in glob.glob(dst+'/**/*',recursive=True):
    if os.path.isfile(f) and f.endswith(TEXT):
        b=open(f,'rb').read()
        nb=b.replace(FC.encode(),NEWFC.encode()).replace(OLD.encode(),BASE.encode()).replace(b'EditorBar:r===void 0?void 0:',b'EditorBar:true?void 0:').replace(b'return e.textDecoder.decode(n)}readJson',('return e.textDecoder.decode(n).split("https://framerusercontent"+".com/").join("'+NEWFC+'")}readJson').encode()).replace(b'if(l.length!==i)throw Error(`Request failed: Unexpected response length`);',b'if(l.length!==i){let q=new Uint8Array(i),p=0;for(let e of n){q.set(l.subarray(e.from,e.to),p);p+=e.to-e.from}l=q}')
        if nb!=b: open(f,'wb').write(nb)
# 2. html
HEAD=('<style>#__framer-badge-container{display:none!important}</style>'
'<script>'+open(os.path.join(ROOT,'tools','formhook.js')).read().strip()+'</script>')
def clean(h):
    h=re.sub(r'<script[^>]*src="https://events\.framer\.com[^"]*"[^>]*></script>','',h)
    h=h.replace(FC,NEWFC).replace(OLD,BASE)
    h=h.replace('</head>',HEAD+'</head>',1)
    return h
paths=json.load(open(RAW+'/_paths.json'))
for p in paths:
    fn=RAW+'/'+(p.strip('/').replace('/','__') or 'index')
    h=open(fn).read()
    if p=='/404':
        open(os.path.join(OUT,'404.html'),'w').write(clean(h)); continue
    d=os.path.join(OUT,p.strip('/')); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(clean(h))
for f in ['robots.txt','sitemap.xml','sitemap_fr.xml','sitemap_en.xml']:
    open(os.path.join(OUT,f),'w').write(open(RAW+'/'+f).read().replace(OLD,BASE))
open(os.path.join(OUT,'.nojekyll'),'w').write('')
print('ok')
