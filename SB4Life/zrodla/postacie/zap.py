import sys;sys.path.insert(0,'/home/claude/post')
from grub import *
def rot(q): x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def poza(t):
    nd=[dict(n) for n in J['nodes']]
    if t is not None:
        a=J['animations'][0]
        for c in a['channels']:
            s=a['samplers'][c['sampler']];T=acc(s['input']).ravel();O=acc(s['output']).astype(float);i=min(np.searchsorted(T,t),len(T)-1);nd[c['target']['node']][c['target']['path']]=O[i]
    M={}
    def go(i,P):
        n=nd[i]
        if 'matrix' in n and not any(k in n for k in ('rotation','translation','scale')): L_=np.array(n['matrix'],float).reshape(4,4).T
        elif 'matrix' in n:
            L_=np.array(n['matrix'],float).reshape(4,4).T
            if 'rotation' in n: L_[:3,:3]=rot(n['rotation'])
            if 'translation' in n: L_[:3,3]=n['translation']
        else:
            L_=np.eye(4);L_[:3,:3]=rot(n.get('rotation',[0,0,0,1]))*np.array(n.get('scale',[1,1,1]));L_[:3,3]=n.get('translation',[0,0,0])
        M[i]=P@L_
        for c in n.get('children',[]): go(c,M[i])
    go(0,np.eye(4));return np.array([M[j] for j in SK['joints']])@IBM
def skin(Vv,t):
    S=poza(t);k=float(np.array(J['nodes'][0]['matrix'])[0]);h=np.c_[Vv,np.ones(len(Vv))];o=np.einsum('vk,vkij,vj->vi',W,S[JN],h);return o[:,:3]/k
def glb(fn,h=1.76):
    JJ=json.loads(json.dumps(J));D=bytearray(B);m=np.array(JJ['nodes'][0]['matrix']);s=.01*h/1.76;k=m[0];JJ['nodes'][0]['matrix']=[float(v/k*s) if i<12 else float(v) for i,v in enumerate(m)]
    def put(a):
        while len(D)%4: D.append(0)
        o=len(D);D.extend(a.astype('<f4').tobytes());JJ['bufferViews'].append(dict(buffer=0,byteOffset=o,byteLength=len(D)-o,target=34962));JJ['accessors'].append(dict(bufferView=len(JJ['bufferViews'])-1,componentType=5126,count=len(a),type='VEC3',min=a.min(0).astype(float).tolist(),max=a.max(0).astype(float).tolist()));return len(JJ['accessors'])-1
    T=[]
    for Dd in (DG,DB): dn=(norm(U+Dd)-N0)[inv];T.append(dict(POSITION=put(Dd[inv].astype('<f4')),NORMAL=put(dn.astype('<f4'))))
    q=JJ['meshes'][0];q['primitives'][0]['targets']=T;q['weights']=[0,0];q['extras']=dict(q.get('extras') or {},targetNames=['Gruby','Brzuch'])
    JJ['asset']['extras']['changes']='Dodane suwaki Gruby i Brzuch, skala poprawiona do 1,76 m (SB4Life)';JJ['buffers']=[dict(byteLength=len(D))]
    js=json.dumps(JJ,separators=(',',':')).encode();js+=b' '*(-len(js)%4)
    while len(D)%4: D.append(0)
    JJ['buffers']=[dict(byteLength=len(D))];js=json.dumps(JJ,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(fn,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(D))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(D))+b'BIN\0'+bytes(D))
def gla(V,F,yaw,k,w,h,gnd=40):
    """gładkie cieniowanie, stopy na wspólnej linii"""
    a=np.radians(yaw);R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);q=V@R.T;nn=norm(V)@R.T;s=2;l=np.array([-.4,.55,.75]);l/=np.linalg.norm(l);cv=np.clip(nn@l,0,1)*.8+.2;im=np.full((h*s,w*s,3),(236,232,228),np.uint8)
    cv2.line(im,(0,(h-gnd)*s),(w*s,(h-gnd)*s),(196,190,184),2);T=q[F];P=(np.stack([T[...,0]*k*s+w*s/2,(h-gnd)*s-T[...,1]*k*s],-1)*16).astype(np.int32);c=cv[F].mean(1);fn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])[:,2]
    for i in np.argsort(T[...,2].mean(1)):
        if fn[i]>0: g=c[i];cv2.fillConvexPoly(im,P[i],(int(140*g+25),int(170*g+25),int(200*g+30)),cv2.LINE_8,4)
    return cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    T=acc(J['animations'][0]['samplers'][0]['input']).ravel();print('anim',T[0],T[-1],len(T));glb('male_suwaki.glb')
    ch=lambda a,c,t:(lambda p:p-[p[:,0].mean(),p[:,1].min(),0])(skin((U+a*DG+c*DB)[inv],t)[first])
    cv2.imwrite('a.jpg',np.hstack([gla(ch(1,0,t),FU,y,3.3,480,720) for t,y in ((T[len(T)//4],0),(T[len(T)//4],60),(T[len(T)//2],30),(T[3*len(T)//4],-40))]))
