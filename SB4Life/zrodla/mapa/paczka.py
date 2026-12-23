# Drzewa z paczki „Gravel Rally tree pack”: wybór gatunków, kolory z wierzchołków -> materiały, mały GLB do Unreala i do podglądu
import json,struct,io,base64,numpy as np
from PIL import Image
SRC='/home/claude/drzewa_zip/source/gravel_rally_tree_pack.glb'
_b=open(SRC,'rb').read();_L=struct.unpack('<I',_b[12:16])[0];J=json.loads(_b[20:20+_L]);B=_b[28+_L:]
TY={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}
def acc(i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];assert 'byteStride' not in v
    return np.frombuffer(B,TY[a['componentType']],a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
MESH={n['name']:n['mesh'] for n in J['nodes'] if 'mesh' in n}
def wymiar(g):
    P=J['meshes'][MESH[g+' (spring)']]['primitives'];A=J['accessors'];lo=np.min([A[p['attributes']['POSITION']]['min'] for p in P],0);hi=np.max([A[p['attributes']['POSITION']]['max'] for p in P],0);return float(hi[1]),float(max(hi[0]-lo[0],hi[2]-lo[2]))
def kmeans(c,k):
    r=np.random.default_rng(1);m=c[r.choice(len(c),k,replace=False)].copy()
    for _ in range(25):
        l=((c[:,None]-m)**2).sum(2).argmin(1)
        for i in range(k):
            if (l==i).any(): m[i]=c[l==i].mean(0)
    return l,m
def zapisz(fn,gat,podglad=False):
    """jeden plik: siatka na gatunek, po kilka odcieni liści jako osobne materiały"""
    D=bytearray();bv=[];ac=[];im=[];tx=[];mt=[];ms=[];IM={};MT={}
    def put(a,tgt=None):
        while len(D)%4: D.append(0)
        o=len(D);D.extend(a if isinstance(a,(bytes,bytearray)) else a.tobytes());v=dict(buffer=0,byteOffset=o,byteLength=len(D)-o)
        if tgt: v['target']=tgt
        bv.append(v);return len(bv)-1
    def ak(a,t,ct,mm=False,tgt=34962,norm=False):
        d=dict(bufferView=put(a,tgt),componentType=ct,count=len(a),type=t)
        if norm: d['normalized']=True
        if mm: d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
        ac.append(d);return len(ac)-1
    def obraz(ti):
        if ti in IM: return IM[ti]
        q=J['images'][J['textures'][ti]['source']];v=J['bufferViews'][q['bufferView']];raw=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']];mime='image/png'
        if podglad:
            i=Image.open(io.BytesIO(raw)).convert('RGBA');i=i.resize((max(64,i.width//4),max(64,i.height//4)) if i.width>=1024 else (i.width//2,i.height//2),Image.LANCZOS);f=io.BytesIO();i.save(f,'WEBP',quality=80);raw=f.getvalue();mime='image/webp'
        im.append(dict(uri='data:image/webp;base64,'+base64.b64encode(raw).decode(),name=q['name'].replace(' ','_')) if podglad else dict(bufferView=put(raw),mimeType=mime,name=q['name'].replace(' ','_')));tx.append(dict(source=len(im)-1,sampler=0));IM[ti]=len(tx)-1;return IM[ti]
    def mater(i,c):
        key=(i,tuple(np.round(c,2)))
        if key in MT: return MT[key]
        m=J['materials'][i];n=dict(name='D_%s_%d'%(m['name'].replace(' ','_'),sum(k[0]==i for k in MT)+1),pbrMetallicRoughness=dict(baseColorTexture=dict(index=obraz(m['pbrMetallicRoughness']['baseColorTexture']['index'])),baseColorFactor=[*np.round(np.minimum(c,1),3).tolist(),1.],metallicFactor=0.,roughnessFactor=m['pbrMetallicRoughness'].get('roughnessFactor',.9)))
        if m.get('alphaMode'): n.update(alphaMode=m['alphaMode'],alphaCutoff=m.get('alphaCutoff',.5),doubleSided=True)
        elif not podglad: n['normalTexture']=dict(index=obraz(m['normalTexture']['index']))
        if m.get('alphaMode') and not podglad: n['pbrMetallicRoughness']['roughnessFactor']=1.;n['extensions']={'KHR_materials_specular':{'specularFactor':0.}}      # liście bez odbić nieba (białe plamy w Unrealu)
        mt.append(n);MT[key]=len(mt)-1;return MT[key]
    for g in gat:
        pr=[]
        for p in J['meshes'][MESH[g+' (spring)']]['primitives']:
            at=p['attributes'];pos=acc(at['POSITION']).astype('<f4');no=acc(at['NORMAL']).astype('<f4');uv=acc(at['TEXCOORD_0']).astype('<f4');co=acc(at['COLOR_0'])[:,:3];ix=acc(p['indices']).reshape(-1,3).astype(np.int64)
            lisc=bool(J['materials'][p['material']].get('alphaMode'));tc=co[ix].mean(1);l,m=kmeans(tc,3 if lisc else 2)
            A=dict(POSITION=ak(pos,'VEC3',5126,True),TEXCOORD_0=ak(uv,'VEC2',5126))
            if podglad: A['NORMAL']=ak(np.column_stack([np.round(no*127),np.zeros(len(no))]).astype('i1'),'VEC3',5120,norm=True);bv[ac[A['NORMAL']]['bufferView']]['byteStride']=4
            else: A['NORMAL']=ak(no,'VEC3',5126)
            for k in range(len(m)):
                I=ix[l==k].ravel()
                if len(I): pr.append(dict(attributes=A,indices=ak(I.astype('<u2') if len(pos)<65535 else I.astype('<u4'),'SCALAR',5123 if len(pos)<65535 else 5125,tgt=34963),material=mater(p['material'],m[k])))
        ms.append(dict(name='Drzewo_'+g.replace(' ','_'),primitives=pr))
    K=dict(asset=dict(version='2.0',generator='SB4Life'),scene=0,scenes=[dict(nodes=list(range(len(ms))))],nodes=[dict(mesh=i,name=m['name']) for i,m in enumerate(ms)],meshes=ms,materials=mt,textures=tx,images=im,samplers=[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)],accessors=ac,bufferViews=bv)
    if not podglad: K['extensionsUsed']=['KHR_materials_specular']
    if podglad: K['extensionsUsed']=K['extensionsRequired']=['KHR_mesh_quantization']
    while len(D)%4: D.append(0)
    K['buffers']=[dict(byteLength=len(D))];return K,bytes(D)
def glb(K,D):
    js=json.dumps(K,separators=(',',':')).encode();js+=b' '*(-len(js)%4);return b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+D
def dobierz(g,h,w,i):
    """gatunek z katalogu + wysokość i szerokość -> model z paczki"""
    c=lambda *l:l[i%len(l)]
    if 'Świerk' in g: return 'Plantation pine'
    if 'Sosna' in g: return c('Pine','Black pine')
    if 'Brzoza' in g: return 'Birch'
    if 'żywopłot' in g: return 'Hedge cypress'
    if 'Żywotnik' in g: return c('Cypress','Hedge cypress') if h>5 else 'Hedge cypress'
    if 'Jałowiec' in g: return 'Juniper'
    if 'Forsycja' in g: return 'Broom'
    if any(s in g for s in ('Brzoskwinia','Jabłoń','Śliwa','Magnolia')): return 'Fruit tree'
    if 'różowymi' in g: return 'Thicket'
    if 'bez liści' in g: return c('Bare locust','Bare oak')
    if 'Krzew' in g: return c('Scrub','Bramble') if h<1.4 else c('Bush','Hazel','Bush')
    if h<3: return c('Scrub','Hazel','Bush')
    if h<6: return c('Sapling','Hornbeam','Sapling')
    if h<9.5: return c('Hornbeam','Locust','Walnut','Beech','Sapling')
    return c('Oak','Beech','Walnut','Locust','Oak')
def las(h,i):
    c=lambda *l:l[(i*7+i//5)%len(l)]
    if h<3: return c('Scrub','Bush','Thicket','Hazel')
    if h<6: return c('Sapling','Hazel','Sapling','Fruit tree','Hornbeam')
    if h<10: return c('Birch','Hornbeam','Locust','Pine','Beech','Plantation pine')
    return c('Oak','Beech','Birch','Black pine','Plantation pine','Walnut','Poplar')
