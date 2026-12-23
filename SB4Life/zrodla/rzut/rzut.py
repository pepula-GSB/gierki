# animacja rzutu z góry (butelka w prawej ręce), 1 s, 30 kl/s. Układ postaci: y w górę, z = przód, x = lewa strona. Puszczenie w RZ=0.47 s
import sys,json,struct,numpy as np
exec(open('/home/claude/post/siad.py').read().split('def poza(')[0])
from scipy.interpolate import PchipInterpolator as PCH
FPS=30;DL=1.0;RZ=0.47
kr=lambda K:(lambda K:PCH(K[:,0],K[:,1:]))(np.array(K,float))
TW=kr([(0,0),(.12,-6),(.38,-38),(.47,8),(.60,30),(.85,6),(1,0)])                    # skręt tułowia (+ w lewo)
BE=kr([(0,0),(.12,2),(.38,-9),(.47,12),(.60,22),(.85,5),(1,0)])                      # pochylenie (+ do przodu)
HP=kr([(0,0,0,0),(.12,0,-.01,0),(.38,.01,-.03,-.08),(.47,-.01,-.04,.05),(.62,-.02,-.07,.10),(.88,0,-.02,.02),(1,0,0,0)])   # przesunięcie bioder x,y,z
# prawa dłoń względem prawego barku (po skręcie) i kierunek łokcia
PD=kr([(0,.02,-.56,.06),(.12,-.06,-.30,.24),(.30,.12,.14,-.10),(.38,.06,.30,-.22),(.47,-.06,.22,.40),(.55,-.22,-.05,.46),(.66,-.34,-.36,.36),(.85,-.08,-.46,.14),(1,.02,-.56,.06)])
PL=kr([(0,.4,0,-1),(.12,1,-.6,-.2),(.38,1,.1,-.5),(.47,.6,-.4,.3),(.66,.3,-.7,.2),(.85,.4,-.2,-.6),(1,.4,0,-1)])
LD=kr([(0,.02,-.56,.06),(.12,0,-.40,.16),(.38,-.04,-.02,.50),(.47,.08,-.22,.32),(.62,.10,-.42,0),(.85,.04,-.52,.06),(1,.02,-.56,.06)])
LL=kr([(0,.4,0,-1),(.38,1,-.6,0),(.62,1,-.2,-.3),(1,.4,0,-1)])
GR=kr([(0,.55),(.44,.62),(.50,.15),(.70,.1),(.85,.35),(1,.35)])                     # zaciśnięcie palców prawej dłoni
sm=lambda a,b,v:float(np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1)))
def klatka(s,t):
    s.start();FR={sd:s.G[s.i[sd+'Foot']][:3,:3].copy() for sd in ('Left','Right')};nr=lambda M:M/np.cbrt(np.linalg.det(M))
    y0=min(s.G0[s.i['LeftFoot']][1,3],s.G0[s.i['RightFoot']][1,3]);x0=abs(s.G0[s.i['LeftUpLeg']][0,3])
    U=100. if s.G0[s.i['Hips']][1,3]>10 else 1.
    tw,be=float(TW(t)[0]),float(BE(t)[0]);d=HP(t)*U
    s.prz('Hips',d);s.obr('Hips',ry(tw*.35)@rx(be*.15))
    for n,k in (('Spine',.25),('Spine1',.22),('Spine2',.18)): s.obr(n,ry(tw*k)@rx(be*.3))
    bl=0
    for sd,z,stopa,yw in (('Left',1,np.array([x0+.04*U,y0,.22*U]),12),('Right',-1,np.array([-x0-.04*U,y0,-.13*U]),-28)):
        s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',stopa,[z*.15,.2,1.]);bl=max(bl,np.linalg.norm(s.p(sd+'Foot')-stopa)/U)
        G=s.G[s.i[sd+'Foot']][:3,:3];s.obr(sd+'Foot',ry(yw)@nr(FR[sd])@np.linalg.inv(nr(G)))
    s.obr('RightShoulder',rz(float(np.interp(t,[0,.38,.47,.6,1],[0,-14,-8,6,0]))))       # bark do góry przy zamachu
    for sd,z,D,P in (('Right',-1,PD,PL),('Left',1,LD,LL)):
        B=s.p(sd+'Arm');Dv=np.array(D(t))*U;T=B+np.array([z*Dv[0],Dv[1],Dv[2]]);Pv=np.array(P(t));s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',T,[z*Pv[0],Pv[1],Pv[2]])
        g=float(GR(t)[0]) if z<0 else .25;ax=s.p(sd+'HandPinky1')-s.p(sd+'HandIndex1');ax/=np.linalg.norm(ax)
        for f in ('Index','Middle','Ring','Pinky'):
            for k,w in (('1',70*g),('2',80*g),('3',40*g)): s.obr(sd+'Hand'+f+k,Ro.from_rotvec(ax*np.radians(w*z)).as_matrix())
    s.obr('Neck',ry(-tw*.45)@rx(-be*.3));s.obr('Head',ry(-tw*.35)@rx(-be*.25))
    return bl
def zrob(f,o,nazwa='Rzut'):
    s=Post(f);N=int(round(DL*FPS))+1;t=np.linspace(0,DL,N).astype('<f4');K=[];b=[]
    for x in t: b.append(klatka(s,float(x)));K.append(s.lok())
    print(f.split('/')[-1],N,'klatek, stopa poza zasięgiem maks',round(max(b),3))
    J=s.J;B=bytearray(s.B);J['animations']=[a for a in J.get('animations',[]) if a['name']!=nazwa]
    def put(a,ty):
        while len(B)%4: B.append(0)
        J['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes));B.extend(a.tobytes());d=dict(bufferView=len(J['bufferViews'])-1,componentType=5126,count=len(a),type=ty)
        if ty=='SCALAR': d.update(min=[float(a.min())],max=[float(a.max())])
        J['accessors'].append(d);return len(J['accessors'])-1
    ti=put(t,'SCALAR');sa=[];ch=[]
    for i,j in enumerate(s.jn):
        if s.par[i]<0: continue
        Q=np.array([k[i][1] for k in K])
        for r in range(1,N):
            if Q[r]@Q[r-1]<0: Q[r]*=-1
        for arr,ty,pa in ((Q,'VEC4','rotation'),(np.array([k[i][0] for k in K]),'VEC3','translation')): sa.append(dict(input=ti,output=put(arr.astype('<f4'),ty),interpolation='LINEAR'));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path=pa)))
    J['animations'].append(dict(name=nazwa,samplers=sa,channels=ch))
    while len(B)%4: B.append(0)
    J['buffers'][0]['byteLength']=len(B);js=json.dumps(J,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(o,'wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(B))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(B))+b'BIN\0'+bytes(B))
if __name__=='__main__':
    for k in (sys.argv[1:] or ['Pepula']): zrob('/mnt/user-data/outputs/Import_postacie/Gracz_%s.glb'%k,'/home/claude/rzut/Gracz_%s.glb'%k)
