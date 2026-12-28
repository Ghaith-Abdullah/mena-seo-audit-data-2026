"""Rebuild the Markdown tables from the study CSV files using Python 3.11+."""
import csv
from pathlib import Path
base = Path(__file__).resolve().parent
def load(name):
    with (base / 'data' / (name + '.csv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f))
html = {r['id']: r for r in load('pages')}
text = [dict(r, market='LB', sector=html[r['id']]['sector']) for r in load('lebanon-text')]
combined = text + load('gulf')
def table(labels, rows):
    print('| ' + ' | '.join(labels) + ' |')
    print('|' + '---|' * len(labels))
    for row in rows:
        print('| ' + ' | '.join(map(str,row)) + ' |')
    print()
def count(group,*fields):
    return sum(all(int(r[k]) for k in fields) for r in group)
print('# Digital friction breakdowns\n\nDO-MENA-2026-12-003 · December 28, 2026\n')
print('Run `python breakdowns.py` in this folder. The tables overlap. All counts describe markers, never checkout requirements or successful sales. See [definitions](METHODOLOGY.md).\n')
for key in ['market','sector']:
    rows = []
    for name in sorted({x[key] for x in combined}):
        group = [x for x in combined if x[key]==name]
        rows.append([name,len(group),count(group,'cart'),count(group,'cart','login'),count(group,'app')])
    table([key.title(),'Extracts','Cart','Cart and login','App wording'], rows)
print('## Same 192 Lebanon hosts, different observation methods\n')
rows = []
for left,right in [('cart','cart'),('login','login'),('app','store'),('whatsapp','whatsapp'),('cash','cash_landing')]:
    values = [(int(r[left]),int(html[r['id']][right])) for r in text]
    rows.append([left,right]+[values.count(pair) for pair in [(1,1),(1,0),(0,1),(0,0)]])
table(['Text','HTML','Both','Text only','HTML only','Neither'],rows)
print('## Lebanon entry HTML and follow-up pages\n')
rows = []
for name in sorted({x['sector'] for x in html.values()})+['Total']:
    group=[x for x in html.values() if name in [x['sector'],'Total']]
    follow=[x for x in group if int(x['policy_pages'])]
    rows.append([name,len(group),count(group,'store'),count(group,'manifest'),count(group,'manifest','store'),sum(int(x['whatsapp']) and x['phone']==x['email']=='0' for x in group),count(group,'cash_landing'),count(group,'cash'),len(follow),count(follow,'cash_landing'),count(follow,'cash')])
table(['Sector','Hosts','Store','Manifest','Both','WhatsApp alone','Cash entry','Cash any','Followed hosts','Entry among followed','Any among followed'],rows)
print('## Direct links per Lebanon landing page\n')
table(['Number of link types','Hosts'],[[n,sum(sum(int(x[k]) for k in ['phone','email','whatsapp'])==n for x in html.values())] for n in range(4)])
print('Link types counted here are telephone, email and WhatsApp.')
