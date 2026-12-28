import csv,glob,json,hashlib,re
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
from collections import Counter
root=Path(__file__).resolve().parents[1]/'data'
def save(name,rows):
 with (root/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def key(h):return hashlib.sha256(h.encode()).hexdigest()
def checks(links):
 result=set()
 for u in links:
  u=u.strip().lower()
  if re.match(r'tel:',u) and len(re.sub(r'\D','',u))>=7:result.add('phone')
  if re.match(r'mailto:[^?]+@',u):result.add('email')
  if re.match(r'https?://(www\.)?(wa\.me|api\.whatsapp\.com|web\.whatsapp\.com)/|whatsapp://send',u):result.add('whatsapp')
 return dict(zip(['phone','email','whatsapp','any'],[int(k in result) for k in ['phone','email','whatsapp']]+[int(bool(result))]))
excluded={r['id']:r['reason'] for f in glob.glob('exclude?.csv') for r in csv.DictReader(open(f))}
audit=[];assets=[];log=[];sample=[]
for n in '12':
 keep=set(map(int,open(f'sample{n}-keep.txt')))
 for i,(r,x) in enumerate(zip(csv.DictReader(open('sample'+n+'.csv')),csv.DictReader(open('sample'+n+'-eligibility.csv'))),1):
  uid=f'{n}-{i:03}'
  sample.append(dict(id=uid,industry=r['industry'],query=r['query'],position=r['position'],host=urlsplit(r['url']).hostname.removeprefix('www.'),selection='attempt' if Path('pages/'+uid+'.json').exists() else 'repeat' if i in keep else 'screened out',reason='' if i in keep else x['reason']))
for p in sorted(Path('pages').glob('*.json')):
 r=json.loads(p.read_text());uid=p.stem
 r['result']=excluded.get(uid,r['result'])
 log.append({k:r.get(k,'') for k in ['id','industry','url','final','result']})
 if r['result']!='html':continue
 raw=p.with_suffix('.html').read_bytes()
 soup=BeautifulSoup(raw,'html.parser')
 links=[a['href'] for a in soup.select('a[href]')]
 source=checks(links)
 rec=dict(id=uid,industry=r['industry'],sha256=hashlib.sha256(raw).hexdigest(),**{'source_'+k:v for k,v in source.items()})
 test=p.with_suffix('.test')
 if not test.exists():continue
 doc=json.loads(test.read_text())
 rec.update({'layout_'+k:v for k,v in checks(doc['links']).items()})
 a=[]
 for im in doc['images']:
  if im['url'].startswith('https://') and im['mime'].startswith('image/') and 200<=im['status']<300 and im['size']>0:
   a.append(im['size']);assets.append(dict(id=uid,url_sha256=key(im['url']),mime=im['mime'],encoded_bytes=im['size']))
 rec.update(images=len(a),total=sum(a),largest=max(a,default=0),over1=sum(z>=1000000 for z in a))
 audit.append(rec)
save('search.csv',sample);save('collection.csv',log);save('observations.csv',audit);save('images.csv',assets)
print(len(sample),len(log),len(audit),len(assets))
print(Counter(x['selection'] for x in sample))
