import re,json,numpy as np
src=open('build.py').read().split("# --- drzewa")[0]
exec(src)
AD=open('addr.txt').read().split(); assert len(AD)==len(B)==173
ST=dict(A='Grawerska',B='Jana III Sobieskiego',C='Kupiecka',D='Zapłocie Małe',E='Szklana',F='Zapłocie Duże')
full=lambda s:'' if s=='-' else ' / '.join(ST[q[0]]+' '+q[1:] for q in s.lstrip('*').split('/'))
PB=[Polygon(p).buffer(0) for k,p in B]
rows=[];i=0
TY=dict(dom='Dom',garaz='Garaż / szopa',hala='Hala',gospodarczy='Budynek gospodarczy',remiza='Remiza')
for j,(k,p) in enumerate(B):
    P=Polygon(p); P=P if P.is_valid else P.buffer(0)
    if P.geom_type!='Polygon' or not area.buffer(-1).contains(P): continue
    d=info[i]; i+=1; a=full(AD[j]); exact=bool(a)
    if not exact:
        n=min((q for q in range(173) if AD[q]!='-'),key=lambda q:PB[q].distance(P)); a='przy '+full(AD[n])
    c=P.centroid
    rows.append(dict(nr=i,adres=a,exact=exact,typ=TY[d['typ']],pow=d['pow_m2'],wys=d['wys_m'],ue=d['nazwa'],x=d['x_cm'],y=d['y_cm'],lat=round(49.822373+c.y/111138.4,6),lon=round(18.993637+c.x/71915.3,6),poly=[[round(float(u),1),round(float(v),1)] for u,v in p]))
assert i==len(info)==156
def key(r):
    s=r['adres'].replace('przy ','').split(' / ')[0]; m=re.match(r'(.+) (\d+)(.*)$',s); return (m[1],int(m[2]),m[3].lower(),not r['exact'],r['nr'])
rows.sort(key=key); json.dump(rows,open('ewid.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(r['exact'] for r in rows),Counter((r['typ'],r['exact']) for r in rows)); 
dup=[a for a,c in Counter(r['adres'] for r in rows if r['exact']).items() if c>1];print('dup',dup)
for r in rows[:8]: print(r['nr'],r['adres'],r['typ'],r['ue'],r['lat'],r['lon'])
print([ (r['nr'],r['adres'],r['typ'],r['ue']) for r in rows if r['typ'] in('Remiza','Hala')])
