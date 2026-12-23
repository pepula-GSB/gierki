# kolizje drzew do Unreala: pień jako kapsuła, gęste iglaki jako wąski rdzeń, krzaki do przejścia. Promienie mierzone z pni w plikach GLB.
import json,struct,numpy as np
BEZ=('Bush','Hazel','Scrub','Bramble','Broom','Thicket','krzak')      # przez to się przechodzi
RDZEN={'Cypress':.27,'Hedge_cypress':.27,'Juniper':.22}               # część szerokości, która zatrzymuje
def siatki(fn):
    b=open(fn,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];k={'SCALAR':1,'VEC3':3}[a['type']];t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']];return np.frombuffer(B,t,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    for m in J['meshes']:
        W=[];A=[]
        for p in m['primitives']:
            V=acc(p['attributes']['POSITION'])[acc(p['indices']).ravel()];A.append(V);q=J['materials'][p['material']]
            if q.get('alphaMode')!='MASK' and not any(s in q['name'] for s in ('Lisc','Jemiola')): W.append(V)
        yield m['name'],np.concatenate(A),(np.concatenate(W).reshape(-1,3,3) if W else np.zeros((0,3,3)))
def przekroj(T,h):
    o=[]
    for a,b in ((0,1),(1,2),(2,0)):
        k=(T[:,a,1]-h)*(T[:,b,1]-h)<0;u=((h-T[k,a,1])/(T[k,b,1]-T[k,a,1]))[:,None];o.append((T[k,a]+(T[k,b]-T[k,a])*u)[:,[0,2]])
    return np.concatenate(o)
o={}
for fn in ('out/SB4Life_drzewa_paczka.glb','out/SB4Life_drzewa.glb'):
    for n,A,T in siatki(fn):
        H=float(A[:,1].max());w=float(max(np.ptp(A[:,0]),np.ptp(A[:,2])));g=n[7:]
        if any(g.startswith(s) or '_krzak_' in n for s in BEZ): o[n]=None;continue
        if g in RDZEN: o[n]=[0,0,round(w*RDZEN[g]*100,1),round(H*85,1)];continue
        P=[przekroj(T,h) for h in (.4,.6,1.,1.4)];P=[p for p in P if len(p)>3];c=np.median([p.mean(0) if 0 else (p.min(0)+p.max(0))/2 for p in P],0);r=float(np.median([max(np.ptp(p,0))/2 for p in P]))
        o[n]=[round(float(c[0])*100,1),round(float(c[1])*100,1),round(float(np.clip(r,.08,.6))*100,1),round(H*55,1)]
json.dump(o,open('out/SB4Life_kolizje.json','w'),indent=0)
for k,v in o.items(): print(k,v)
