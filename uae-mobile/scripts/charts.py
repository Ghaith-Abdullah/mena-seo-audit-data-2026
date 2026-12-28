from PIL import Image, ImageDraw, ImageFont
import csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((root/'data'/'observations.csv').open()))
ink='#102D40';teal='#006F6B';gold='#BB5829';muted='#456074'
def text(x,y,s,size=30,c=ink,b=False):
 f=ImageFont.truetype('/usr/share/fonts/truetype/open-sans/OpenSans-'+('Bold' if b else 'Regular')+'.ttf',size)
 assert x+f.getlength(s)<1440,(s,f.getlength(s))
 d.text((x,y),s,font=f,fill=c)
def start(title,sub):
 global im,d
 im=Image.new('RGB',(1440,884),'#F6F8F6');d=ImageDraw.Draw(im)
 text(65,42,'DYNAMIC ORD     /     UAE MOBILE WEB STUDY                                     DEC 2026',26,teal,True)
 text(62,100,title,52,ink,True);text(65,188,sub,30,muted)
def save(name):
 d.line((62,775,1375,775),fill='#bacdc9',width=2)
 text(65,801,'Ghaith Abdullah    /    Script-disabled mobile replay    /    1 MB = 1,000,000 bytes',27,muted)
 im.save(root/name)
start('Which pages reached 2 MB of images?', 'Completed HTTPS image transfers in seven seconds, grouped by search topic')
for i,(key,label) in enumerate([('property','Real estate'),('luxury','Luxury assets'),('setup','Business setup'),('crypto','Crypto services')]):
 group=[r for r in rows if r['industry']==key]
 a=sum(int(r['total'])>=2000000 for r in group)
 y=290+i*112
 text(65,y,label,33,ink,True)
 d.rounded_rectangle((415,y,1085,y+48),9,'#dee7e6')
 if a:d.rounded_rectangle((415,y,415+670*a/len(group),y+48),9,teal)
 text(1120,y,f'{a}/{len(group)}   {a/len(group):.0%}',32,ink,True)
save('sectors.png')
start('Would one image fix the problem?', 'Two property pages. Each bar shows the total recorded image traffic.')
for i,k in enumerate(['1-084','1-128']):
 r=next(r for r in rows if r['id']==k)
 a,b=int(r['largest'])/1e6,int(r['total'])/1e6
 y=288+i*210
 text(65,y,f"Page {k}    /    {r['images']} images    /    {b:.2f} MB",34,ink,True)
 d.rectangle((65,y+68,65+b*140,y+127),teal)
 d.rectangle((65,y+68,65+a*140,y+127),gold)
 text(65,y+138,f'Largest image   {a:.2f} MB',30,gold,True)
 text(610,y+138,f'All other images   {b-a:.2f} MB',30,teal,True)
save('comparison.png')
