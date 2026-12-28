import csv,statistics
from pathlib import Path
from collections import Counter,defaultdict
def read(n):return list(csv.DictReader((Path(__file__).resolve().parents[1]/'data'/(n+'.csv')).open()))
obs=read('observations')
a=defaultdict(list)
for x in read('images'):a[x['id']].append(int(x['encoded_bytes']))
for r in obs:
 b=a[r['id']]
 assert (len(b),sum(b),max(b,default=0),sum(z>=1000000 for z in b))==tuple(int(r[k]) for k in ('images','total','largest','over1'))
for group in ['setup','property','crypto','luxury','all']:
 rows=[r for r in obs if group in ('all',r['industry'])]
 if not rows:continue
 heavy=[r for r in rows if int(r['total'])>=2000000]
 print(group,len(rows),'any images',sum(int(r['images'])>0 for r in rows),'2MB',len(heavy),'5MB',sum(int(r['total'])>=5000000 for r in rows),'1MB file',sum(int(r['over1'])>0 for r in rows),'still2',sum(int(r['total'])-int(r['largest'])>=2000000 for r in heavy))
 for t in ['source','layout']:
  print(t,[sum(int(r[t+'_'+k]) for r in rows) for k in ['any','phone','whatsapp','email']])
 print('lost',sum(r['source_any']=='1' and r['layout_any']=='0' for r in rows))
search=read('search')
log=read('collection')
assert len(search)==430 and len(log)==199 and len(obs)==171
assert len(set(x['sha256'] for x in obs))==171
assert {r['id'] for r in search if r['selection']=='attempt'}=={r['id'] for r in log}
assert {r['id'] for r in log if r['result']=='html'}=={r['id'] for r in obs}
assert set(a)<={r['id'] for r in obs}
for limit in [1000000,2000000,5000000]:
 group=[r for r in obs if int(r['total'])>=limit]
 print(limit,len(group),sum(int(r['total'])-int(r['largest'])>=limit for r in group),'still above or at threshold')
for k in ('1-084','1-128','2-100','1-089'):
 r=next(r for r in obs if r['id']==k)
 print(k,r['images'],r['total'],r['largest'],int(r['total'])-int(r['largest']))
print(Counter(r['result'] for r in log))
print('images',sum(map(len,a.values())))
large=[r for r in obs if int(r['total'])>=2000000]
assert len(large)==42 and sum(int(r['total'])-int(r['largest'])>=2000000 for r in large)==33
assert sum(int(r['largest'])<1000000 for r in large)==24
assert sum(int(r['total'])-int(r['largest'])/2<2000000 for r in large)==5
assert sum(map(len,a.values()))==4420
