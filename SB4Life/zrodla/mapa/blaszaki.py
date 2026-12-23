# Garaże blaszane: jeden moduł "Blaszak" (3,4 x 5,6 m), podwójny = dwa obok siebie. Wystarczy dopisać numer budynku do LISTA.
# ZASADA: brama patrzy prosto na najbliższy dom albo ulicę (podjazdy się nie liczą). Strona zasłonięta innym garażem lub szopą odpada.
#         Blaszaki stojące obok siebie (do 8 m) patrzą w tę samą stronę. RECZNIE = kierunek bramy wpisany ręcznie, gdy zasada się myli.
import numpy as np,json,load
from shapely.geometry import Polygon,LineString
LISTA=[90,120,126,129,130,131,132];RECZNIE={120:(0.,-1.),129:(.92,.39),131:(.93,.36)}      # 120: bramą na południe
DACH={129:'Blaszak_czerwony'}          # wyjątki: inny moduł (czerwony dach) dla numeru
W,D=3.4,5.6
def front():
    """{nr: (kierunek bramy, ile sztuk, skala w planie, skala wysokości, na co patrzy)}"""
    E=json.load(open('ewid.json'));P={e['nr']:Polygon(e['poly']).buffer(0) for e in E};T={e['nr']:e['typ'] for e in E};A={e['nr']:e['adres'] for e in E};R=[(n,LineString(p)) for t,n,p in load.roads() if t in('residential','tertiary')];K={}
    for nr in LISTA:
        r=np.array(P[nr].minimum_rotated_rectangle.exterior.coords)[:4];c=r.mean(0);e=r[1]-r[0],r[2]-r[1];L=[float(np.hypot(*q)) for q in e];o=[]
        for k in (0,1):          # który bok jest frontem i ile sztuk się w nim mieści
            for n in (1,2,3): o.append((abs(np.log(L[k]/(W*n)))+abs(np.log(L[1-k]/D)),k,n))
        if nr in RECZNIE: o=[q for q in o if abs(e[1-q[1]]/L[1-q[1]]@np.array(RECZNIE[nr],float))>.7]
        _,k,n=min(o);g=e[1-k]/L[1-k];l=e[k]/L[k];s=float(np.clip(min(L[k]/(W*n),L[1-k]/D),.9,1.1));s=1. if abs(s-1)<.06 else round(s,2);w=[]
        for f in (g,-g):
            S=Polygon([c+l*L[k]/2,c-l*L[k]/2,c-l*L[k]/2+f*80,c+l*L[k]/2+f*80]);h=[(P[nr].distance(q.intersection(S)),'dom %d'%j if T[j] in('Dom','Remiza') else None) for j,q in P.items() if j!=nr and q.intersects(S)]+[(P[nr].distance(q.intersection(S)),'ul. '+m) for m,q in R if q.intersects(S)]
            h=min(h,key=lambda t:t[0]) if h else (999.,None);w.append((h[0] if h[1] else 500+h[0]*0,h[1],f))
        d,cel,f=min(w,key=lambda t:t[0]);K[nr]=[f,n,s,1. if s==1. else round((1+s)/2+.01,2),cel or 'brak',d]
    for nr in LISTA:             # sąsiedzi w tę samą stronę co ten, który ma bliżej do celu
        S=[m for m in LISTA if P[m].distance(P[nr])<8];b=min(S,key=lambda m:K[m][5])
        if b!=nr and abs(K[b][0]@K[nr][0])>.8 and K[b][0]@K[nr][0]<0: K[nr][0]=-K[nr][0];K[nr][4]='jak %d'%b
    for nr,f in RECZNIE.items():
        f=np.array(f,float)
        if K[nr][0]@f<0: K[nr][0]=-K[nr][0];K[nr][4]='ręcznie'
    return {nr:(v[0],v[1],v[2],v[3],v[4],A[nr]) for nr,v in K.items()}
def zrob(zt,B):
    """zwraca {nr:(poziom, G, układ, wysokość)}; B – obrysy wg numeru"""
    o={}
    for nr,(u,n,s,t,cel,_) in front().items():
        c=np.array(Polygon(B[nr]).minimum_rotated_rectangle.centroid.coords[0]);ey=-u;ex=np.array([ey[1],-ey[0]])      # ey do tyłu, ex w prawo patrząc od frontu
        org=c-ex*W*s*n/2-ey*D*s/2;Z=[]
        for i in range(n):          # każda sztuka na własnym poziomie, na spadku schodek
            H=np.array([[float(zt(*(org+ex*W*s*(i+a)+ey*b))) for a in (0,.25,.5,.75,1)] for b in np.linspace(0,D*s,5)]);Z.append(max(H[0].max()+.02,min(H.max()+.01,H[0].max()+.3)))
        print('blaszak',nr,'x',n,'skala',s,t,'front',u.round(2),'na:',cel,'poziomy',np.round(Z,2),'teren front',H[0].max().round(2),'tyl',H[-1].max().round(2))
        o[nr]=(Z[0],{'MODUL':[(DACH.get(nr,'Blaszak'),i*W*s,0.,Z[i]-Z[0],1.,0.,s,t) for i in range(n)],'SKRZ':[dict(mod='Blaszak_brama',p=(i*W*s,.08*s,Z[i]-Z[0]+2.06*t),teraz=(1.,0.),inaczej=(1.,0.),w=3.4*s,ruch='uchyl',zamk=True,s=s,t=t) for i in range(n)]},(org,ex,ey),2.5*t)
    return o
