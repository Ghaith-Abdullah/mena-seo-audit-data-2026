import csv,hashlib,json,datetime as dt
from urllib.parse import urlsplit
from pathlib import Path
p=Path(__file__).resolve().parent
def rows(n):
 with (p/'data'/(n+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
def count(rr,*keys):return sum(all(int(r[k]) for k in keys) for r in rr)
for f in json.loads((p/'metadata.json').read_text())['distribution']:
 assert hashlib.sha256((p/'data'/f['name']).read_bytes()).hexdigest()==f['sha256']
a,g,l,f,q=map(rows,['pages','gulf','lebanon-text','followups','queries'])
assert len(q)==100 and sum(int(r['returned']) for r in q)==2136
assert len(a)==200 and len(g)==300 and len(l)==192
assert len({urlsplit(r.get('final') or r['url']).hostname.removeprefix('www.') for r in a+g})==500
assert len({r['id'] for r in l})==192 and {r['id'] for r in l}<={r['id'] for r in a}
assert [sum(r['market']==m for r in g) for m in ['AE','SA','QA','KW']]==[100,100,50,50]
assert (count(g+l,'cart'),count(g+l,'cart','login'),count(g+l,'app'))==(173,101,50)
assert len(f)==78 and len({r['id'] for r in f})==58
assert all(int(r['policy_pages'])==sum(b['id']==r['id'] for b in f) for r in a)
assert (count(a,'cart'),count(a,'cart','login'),count(a,'whatsapp'))==(72,48,124)
assert sum(r['whatsapp']=='1' and r['phone']==r['email']=='0' for r in a)==25
assert (count(a,'store'),count(a,'manifest'),count(a,'manifest','store'))==(17,36,5)
retail=[r for r in a if r['sector'] in 'fashion home electronics beauty food grocery'.split()]
assert (len(retail),count(retail,'cash'),count(retail,'cash','card'),count(a,'cash_landing'),count(a,'cash'))==(122,60,9,51,60)
articles=json.loads((p/'schedule.json').read_text(encoding='utf8'))['articles']
assert len({r['slug'] for r in articles})==len(articles)==7
for r,n in zip(articles,[0,2,4,7,9,11,14]):
 assert dt.datetime.fromisoformat(r['scheduledPublication'])==dt.datetime(2026,12,30,7,tzinfo=dt.timezone.utc)+dt.timedelta(days=n)
 assert (p/'figures'/r['figure'].split('/')[-1]).is_file()
print('Digital friction: 500 hosts, 492 extracts, 200 HTML records, 78 additional pages, seven dates verified.')
for r in articles:
 assert r["coverAlt"] and (p/"covers"/r["cover"].split("/")[-1]).is_file()
import subprocess, sys
tables = subprocess.check_output([sys.executable, '-X', 'utf8', str(p/'breakdowns.py')], text=True, encoding='utf8')
assert tables == (p/'BREAKDOWNS.md').read_text(encoding='utf8')
