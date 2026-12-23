# katalog drzew: gatunki ze zdjęć; dane zapisuje build.py do katalog.json
import json,csv,numpy as np
from collections import defaultdict
D={6:'Remiza OSP i pętla',18:'Rampa SB',60:'Dom Kamyka',61:'Dom 61',62:'Dom Bastuli',68:'Dom 68',77:'Dom 77',86:'Dom 86',902:'Róg Grawerskiej i Sobieskiego',78:'Dom Lucyny',80:'Dom Matewa',81:'Dom Bubunia',82:'Dom 82',85:'Dom Maryśki',91:'Skrzyżowanie (przy słupie)',92:'Garaż Bastuli',143:'Dom Pepuli',900:'Lasek przy Zapłociu'}
def gat(nr,k,mt,h):
    M=set(mt)
    if k=='swierk': return ('Żywotnik (tuja)','prawdopodobny') if nr==18 else ('Świerk pospolity','prawdopodobny')
    if k=='sosna': return 'Sosna zwyczajna','prawdopodobny'
    if k=='brzoza': return 'Brzoza brodawkowata','pewny'
    if k=='tuja': return 'Żywotnik (tuja)','prawdopodobny'
    if k=='jemiolowe': return 'Drzewo liściaste z jemiołą','nierozpoznany'
    if k=='drzewo': return 'Drzewo liściaste bez liści','nierozpoznany'
    if k=='owocowe': return ('Brzoskwinia lub śliwa, różowe kwiaty','prawdopodobny') if 'Kwiaty' in M else ('Śliwa lub czereśnia, białe kwiaty','prawdopodobny') if 'Kwiaty_biale' in M else ('Jabłoń','prawdopodobny')
    if k=='krzew': return ('Magnolia','prawdopodobny') if 'Kwiaty' in M else ('Krzew liściasty','nierozpoznany')
    if k=='krzak':
        if nr==85: return 'Żywotnik (tuja), żywopłot','prawdopodobny'
        if nr==81: return 'Jałowiec','prawdopodobny'
        if 'Liscie_zolte' in M: return 'Forsycja','prawdopodobny'
        if 'Kwiaty' in M: return 'Krzew z różowymi kwiatami','nierozpoznany'
        return 'Krzew liściasty','nierozpoznany'
    return 'Drzewo liściaste','nierozpoznany'
def opis(n,mt,h):
    a=n.split('_')
    if a[1]=='aleja': return ('Okolica skrzyżowania, ze zdjęcia lotniczego','Drzewo liściaste','nierozpoznany')
    if a[1]=='las': return ('Obrzeża mapy (lasy, zarośla, sady)','Drzewo liściaste','umowny')
    nr=int(a[1]);return (D[nr],*gat(nr,a[2],mt,h))
if __name__=='__main__':
    R=json.load(open('katalog.json'));G=defaultdict(list)
    for r in R: G[r[1],r[2],r[3]].append(r)
    with open('out/katalog_drzew.csv','w',newline='',encoding='utf-8-sig') as f: csv.writer(f,delimiter=';').writerows([['Nazwa w Unrealu','Miejsce','Gatunek ze zdjęć','Pewność','Wysokość m','Szerokość m','X m (wschód)','Y m (południe)','Model z paczki']]+[[str(v).replace('.',',') if isinstance(v,float) else v for v in r] for r in R])
    for (o,g,c),v in sorted(G.items()): print(json.dumps([o,g,c,len(v),min(r[4] for r in v),max(r[4] for r in v),round(float(np.mean([r[5] for r in v])),1),', '.join(sorted({r[8] for r in v}))],ensure_ascii=False))
