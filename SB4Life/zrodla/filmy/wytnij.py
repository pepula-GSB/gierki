# wycina z glb wybrane siatki (z materiałami i teksturami) do osobnego pliku; opcjonalnie przycina trójkąty do prostokąta xz
import json,struct,sys,numpy as np
def czytaj(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:28+n+J['buffers'][0]['byteLength']];return J,B
CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(J,B,i):
    a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);d=np.dtype(CT[a['componentType']]);c=NC[a['type']];st=v.get('byteStride',0)
    if st and st!=d.itemsize*c: raw=np.frombuffer(B,np.uint8,a['count']*st,o).reshape(a['count'],st)[:,:d.itemsize*c].copy();return raw.view(d).reshape(a['count'],c)
    return np.frombuffer(B,d,a['count']*c,o).reshape(a['count'],c).copy()
def wytnij(f,nazwy,o,box=None):
    J,B=czytaj(f);D=bytearray();bv=[];ac=[];mt={};tx={};im={};me=[];no=[]
    def put(a,ty,tg=None,mm=False):
        while len(D)%4: D.append(0)
        v=dict(buffer=0,byteOffset=len(D),byteLength=a.nbytes)
        if tg: v['target']=tg
        bv.append(v);D.extend(a.tobytes());d=dict(bufferView=len(bv)-1,componentType={np.dtype('float32'):5126,np.dtype('uint32'):5125}[a.dtype],count=len(a),type=ty)
        if mm: d['min']=a.min(0).astype(float).tolist();d['max']=a.max(0).astype(float).tolist()
        ac.append(d);return len(ac)-1
    M2=[];T2=[];I2=[]
    def tex(i):
        if i in tx: return tx[i]
        t=dict(J['textures'][i]);s=t.get('source')
        if s is not None:
            if s not in im:
                g=dict(J['images'][s]);v=J['bufferViews'][g['bufferView']];raw=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
                while len(D)%4: D.append(0)
                bv.append(dict(buffer=0,byteOffset=len(D),byteLength=len(raw)));D.extend(raw);g['bufferView']=len(bv)-1;im[s]=len(I2);I2.append(g)
            t['source']=im[s]
        t.pop('sampler',None);tx[i]=len(T2);T2.append(t);return tx[i]
    def mat(i):
        if i in mt: return mt[i]
        m=json.loads(json.dumps(J['materials'][i]))
        def fix(d):
            for k,v in list(d.items()):
                if isinstance(v,dict):
                    if 'index' in v and k.endswith('Texture'): v['index']=tex(v['index'])
                    else: fix(v)
        fix(m);mt[i]=len(M2);M2.append(m);return mt[i]
    for k,m in enumerate(J['meshes']):
        if not any(n in m['name'] for n in nazwy): continue
        pr=[]
        for p in m['primitives']:
            P=acc(J,B,p['attributes']['POSITION']).astype('<f4');F=acc(J,B,p['indices']).reshape(-1,3).astype('<u4')
            if box:
                c=P[F].mean(1);ok=(c[:,0]>box[0])&(c[:,0]<box[1])&(c[:,2]>box[2])&(c[:,2]<box[3]);F=F[ok]
                if not len(F): continue
            A=dict(POSITION=put(P,'VEC3',34962,True))
            for a in ('NORMAL','TEXCOORD_0'):
                if a in p['attributes']: A[a]=put(acc(J,B,p['attributes'][a]).astype('<f4'),{'NORMAL':'VEC3','TEXCOORD_0':'VEC2'}[a],34962)
            q=dict(attributes=A,indices=put(F.reshape(-1,1),'SCALAR',34963))
            if 'material' in p: q['material']=mat(p['material'])
            pr.append(q)
        if pr: me.append(dict(name=m['name'],primitives=pr));no.append(dict(name=m['name'],mesh=len(me)-1))
    while len(D)%4: D.append(0)
    G=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=list(range(len(no))))],nodes=no,meshes=me,materials=M2,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=len(D))])
    if T2: G['textures']=T2;G['images']=I2
    js=json.dumps(G,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
    open(o,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D))
    print(o,[m['name'] for m in me],round(len(D)/1e6,1),'MB')
if __name__=='__main__':
    wytnij('/home/claude/sb/out/SB4Life_modele_2.glb',['Bud_018'],'/home/claude/film/rampa.glb')
