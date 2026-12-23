# odchudza plik postaci: bez suwaków sylwetki, tekstury twarzy i ubrań jako JPG
import json,struct,io,sys,numpy as np
from PIL import Image
def lekki(f,o):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:]
    for m in J['meshes']:
        m.pop('weights',None);m.pop('extras',None)
        for p in m['primitives']: p.pop('targets',None)
    uz=set()
    for m in J['meshes']:
        for p in m['primitives']: uz|=set(p['attributes'].values())|{p['indices']}
    for s in J['skins']: uz.add(s['inverseBindMatrices'])
    for a in J['animations']:
        a['channels']=[c for c in a['channels'] if c['target']['path']!='weights']
        for s in a['samplers']: uz|={s['input'],s['output']}
    out=bytearray();bv=[];ac=[];mp={}
    def wst(d,tg=None):
        while len(out)%4: out.append(0)
        v=dict(buffer=0,byteOffset=len(out),byteLength=len(d));
        if tg: v['target']=tg
        out.extend(d);bv.append(v);return len(bv)-1
    C={5121:1,5123:2,5125:4,5126:4};N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
    for i in sorted(uz):
        a=dict(J['accessors'][i]);v=J['bufferViews'][a['bufferView']];assert not v.get('byteStride');k=v.get('byteOffset',0)+a.get('byteOffset',0);a['bufferView']=wst(B[k:k+a['count']*C[a['componentType']]*N[a['type']]],v.get('target'));a.pop('byteOffset',None);mp[i]=len(ac);ac.append(a)
    for im in J.get('images',[]):
        v=J['bufferViews'][im['bufferView']];d=B[v['byteOffset']:v['byteOffset']+v['byteLength']];x=Image.open(io.BytesIO(d)).convert('RGB');q=io.BytesIO();x.save(q,'JPEG',quality=92);q=q.getvalue()
        if len(q)<len(d): d=q;im['mimeType']='image/jpeg'
        im['bufferView']=wst(d)
    for m in J['meshes']:
        for p in m['primitives']: p['attributes']={k:mp[v] for k,v in p['attributes'].items()};p['indices']=mp[p['indices']]
    for s in J['skins']: s['inverseBindMatrices']=mp[s['inverseBindMatrices']]
    for a in J['animations']:
        for s in a['samplers']: s['input']=mp[s['input']];s['output']=mp[s['output']]
    while len(out)%4: out.append(0)
    J.update(bufferViews=bv,accessors=ac,buffers=[dict(byteLength=len(out))]);js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(o,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(out))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(out))+b'BIN\0'+bytes(out));print(o,round(len(out)/1e6,1),'MB',[(a['name']) for a in J['animations']])
if __name__=='__main__': lekki(sys.argv[1],sys.argv[2])
