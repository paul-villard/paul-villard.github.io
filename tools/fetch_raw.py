import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import re, os, urllib.request, json
OLD="https://paulvillard.framer.website"
RAW=os.path.join(ROOT,".cache","raw"); os.makedirs(RAW,exist_ok=True)
def get(u):
    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    try: r=urllib.request.urlopen(req); return r.status, r.read()
    except urllib.error.HTTPError as e: return e.code, e.read()
paths=[]
for sm in ['/sitemap_fr.xml','/sitemap_en.xml']:
    _,t=get(OLD+sm); paths+= [u.replace(OLD,'') or '/' for u in re.findall(r'<loc>([^<]+)</loc>',t.decode())]
paths.append('/404')
for p in paths+['/robots.txt','/sitemap.xml','/sitemap_fr.xml','/sitemap_en.xml']:
    s,b=get(OLD+p)
    fn=RAW+'/'+(p.strip('/').replace('/','__') or 'index')
    open(fn,'wb').write(b)
json.dump(paths,open(RAW+'/_paths.json','w'))
print(len(paths))
