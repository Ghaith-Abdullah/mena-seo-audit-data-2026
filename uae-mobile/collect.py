from urllib.parse import urlsplit,urljoin,parse_qsl,urlencode
from urllib.robotparser import RobotFileParser
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,requests,json,sys,re
from bs4 import BeautifulSoup
def clean(url):
 p=urlsplit(url)
 return p._replace(fragment='',query=urlencode([(k,v) for k,v in parse_qsl(p.query) if k.lower() not in ('msockid','trk','el_ref','fbclid','gclid','li_ed','ref','affiliate') and not k.startswith('utm_')])).geturl()
def frame(n):
 keep=set(map(int,open('sample'+n+'-keep.txt')))
 seen=set()
 for i,r in enumerate(csv.DictReader(open('sample'+n+'.csv')),1):
  url=clean(r['url'])
  h=urlsplit(url).hostname.removeprefix('www.')
  if i not in keep or h in seen or h in ['exchangedesk.io','gulfgatewaycsp.ae']:continue
  seen.add(h)
  yield dict(id=f'{n}-{i:03}',industry=r['industry'],host=h,url=url)
def get(row):
 p=Path('pages')/row['id']
 if p.with_suffix('.json').exists():return
 s=requests.Session()
 s.headers['User-Agent']='Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36 UAEPageStudy/1.0'
 url=row['url']
 try:
  rules={}
  for k in range(6):
   base=urljoin(url,'/robots.txt')
   if base not in rules:
    rr=s.get(base,timeout=8)
    if rr.status_code not in (404,410,200):row['result']='robots '+str(rr.status_code);break
    parser=RobotFileParser()
    parser.parse(rr.text.splitlines() if rr.ok else [])
    rules[base]=parser
   if not rules[base].can_fetch('UAEPageStudy',url):row['result']='robots excluded';break
   r=s.get(url,allow_redirects=False,timeout=12)
   if r.is_redirect:url=urljoin(url,r.headers['Location']);continue
   row['final']=clean(url)
   row['result']=str(r.status_code)
   if r.status_code==200 and 'html' in r.headers.get('Content-Type',''):
    p.with_suffix('.html').write_bytes(r.content)
    row['result']='html'
   break
  else:row['result']='redirect limit'
 except Exception as e:row['result']=type(e).__name__
 p.with_suffix('.json').write_text(json.dumps(row))
if __name__=='__main__':
 with ThreadPoolExecutor(12) as ex:list(ex.map(get,frame(sys.argv[1])))
