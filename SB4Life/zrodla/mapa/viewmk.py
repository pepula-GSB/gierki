import json
from shapely.geometry import Polygon
KEY={18:'Rampa SB',97:'Mur z graffiti',6:'Remiza OSP',73:'Sklep spożywczy',62:'Dom Bastuli',92:'Garaż u Bastuli',143:'Dom Pepuli',85:'Dom Maryśki',78:'Dom Lucyny',100:'Dom Psotnika',60:'Dom Kamyka',80:'Dom Matewa',112:'Warsztat Matewa',144:'Szopa Pepuli',81:'Dom Bubunia',145:'Garaż Bubunia'}
v=json.load(open('view.json'));info={d['nazwa']:d for d in json.load(open('budynki.json'))};R=json.load(open('ewid.json'))
v['b']=[[r['nr'],KEY.get(r['nr'],r['adres']),r['typ'],r['ue'],r['wys'],round(info[r['ue']]['z_cm']/100,1),r['poly']] for r in R if r['ue'] in info]
v['lab']=[l for l in v['lab'] if not l[0].startswith('Dom ')]
for r in R:
    if r['nr'] in KEY:
        c=Polygon(r['poly']).centroid;v['lab'].insert(1,[KEY[r['nr']],round(c.x,1),round(info[r['ue']]['z_cm']/100+r['wys']+2,1),round(-c.y,1),'key'])
import auto_podglad;v['m2']=auto_podglad.dane()
s=open('page.tpl').read();open('index.html','w').write(s.replace('/*DATA*/',json.dumps(v,separators=(',',':'),ensure_ascii=False)))
# wersja do podglądu w sieci: dane brył w osobnym pliku (limit 32 MB na plik)
import os
os.makedirs('pub',exist_ok=True);w=dict(v);m=w.pop('m');x=s.replace('/*DATA*/',json.dumps(w,separators=(',',':'),ensure_ascii=False))
i=x.index('<script>{');x=x[:i]+'<script src="dane.js"></script>\n'+x[i:];j=x.index('const D=');k=x.index('\n',j);x=x[:k]+'\nD.m=window.SB_DANE;'+x[k:]
open('pub/index.html','w').write(x);open('pub/dane.js','w').write('window.SB_DANE='+json.dumps(m,separators=(',',':'),ensure_ascii=False)+';')
