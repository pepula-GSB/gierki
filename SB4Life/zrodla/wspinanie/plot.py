# wspinanie przez płot: animacja liczona tymi samymi wzorami, co ruch postaci w Blueprincie (tor). Jednostki: metry, przód = +z, płot w płaszczyźnie a=0
import sys,json,struct,numpy as np
exec(open('/home/claude/post/siad.py').read().split('def poza(')[0])
from scipy.interpolate import PchipInterpolator as PCH
T1,T2=.75,.95;FPS=30
def tor(t):
    """(a, r): środek postaci względem płotu i stopy względem wierzchu płotu"""
    p1=np.clip(t/T1,0,1);p2=np.clip((t-T1)/T2,0,1);return -.42+.12*p1+1.35*p2,-2.+1.05*p1+1.1*p2*(1-p2)-.1*p2
kr=lambda K:(lambda K:PCH(K[:,0],K[:,1:]))(np.array(K,float))
sm=lambda a,b,v:float(np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1)))
A=T1;E=T1+T2;q=lambda p:A+p*T2
# stopy (kostka) w układzie płotu: t, s (przed płotem -, za +), h względem wierzchu, x na bok, pochylenie stopy
PR=kr([(0,-.36,-1.89,.11,10),(.10,-.36,-1.85,.11,10),(.28,-.30,-1.32,.13,-18),(.55,-.28,-1.28,.13,-5),(A,-.32,-.90,.14,10),(q(.10),-.30,-.30,.30,25),(q(.22),-.08,.17,.34,30),(q(.34),.22,.12,.28,20),(q(.50),.50,-.30,.17,15),(q(.72),.80,-.62,.13,22),(E,1.00,-.93,.12,16)])
LE=kr([(0,-.40,-1.89,.11,10),(.25,-.36,-1.86,.11,28),(.42,-.28,-1.05,.14,-15),(.60,-.28,-1.02,.14,-5),(A,-.28,-.98,.14,12),(q(.16),-.32,-.80,.15,35),(q(.30),-.36,-.22,.24,48),(q(.44),-.12,.16,.33,40),(q(.56),.18,.16,.30,28),(q(.70),.55,-.28,.20,18),(q(.85),.82,-.65,.14,18),(E,1.06,-.95,.12,12)])
def klatka(s,t):
    a,r=tor(t);p1=np.clip(t/T1,0,1);p2=np.clip((t-T1)/T2,0,1);s.start();FR={sd:s.G[s.i[sd+'Foot']][:3,:3].copy() for sd in ('Left','Right')}
    W=lambda S,h,x:np.array([x,h-r,S-a])          # z układu płotu do układu postaci
    le=float(np.interp(p2,[0,.15,.45,.75,1],[10,34,46,22,8])) if t>T1 else float(np.interp(p1,[0,.5,1],[-4,2,10]));rol=-13*np.sin(np.pi*np.clip((p2-.05)/.6,0,1))
    s.obr('Hips',rz(rol)@rx(le*.5));s.obr('Spine',rx(le*.25)@rz(-rol*.4));s.obr('Spine1',rx(le*.2)@rz(-rol*.3));s.obr('Spine2',rx(le*.1))
    hp=s.p('Hips');d=np.array([.05*np.sin(np.pi*np.clip((p2-.05)/.6,0,1)),-.06*sm(.75,1,p2)-.05*np.sin(np.pi*p1)+.10*np.sin(np.pi*np.clip((p2-.05)/.65,0,1)),-.05*np.sin(np.pi*np.clip(p2/.7,0,1))]);s.prz('Hips',d);bl=0
    for sd,z,K in (('Left',1,LE),('Right',-1,PR)):
        S,h,x,th=K(t);T=W(S,h,z*x);out=.15+2.2*max(0,x-.14)/.2;s.ik(sd+'UpLeg',sd+'Leg',sd+'Foot',T,[z*out,.35*max(0,x-.14)/.2,1.]);bl=max(bl,np.linalg.norm(s.p(sd+'Foot')-T))
        G=s.G[s.i[sd+'Foot']][:3,:3];R=FR[sd];nr=lambda M:M/np.cbrt(np.linalg.det(M));s.obr(sd+'Foot',ry(z*(8+50*max(0,x-.14)/.2))@rx(th)@nr(R)@np.linalg.inv(nr(G)))
    # dłonie: sięgają, trzymają wierzch, puszczają
    for sd,z,a0,a1 in (('Left',1,.34,.52),('Right',-1,.46,.66)):
        ch=1-sm(a0,a1,p2);g=W(.0,.02,z*.23);B=s.p(sd+'Arm');wol=B+np.array([z*.30,-.34,.16])+np.array([z*.06,.14,0])*np.sin(np.pi*p2);T=wol+(g-wol)*ch
        n=sm(.0,.10,t);T=T+np.array([0,-.10,-.06])*(1-n)
        s.ik(sd+'Arm',sd+'ForeArm',sd+'Hand',T,[z*(.55+.5*p1),-.6+.9*sm(0,.5,p2),-.7]);bl_=np.linalg.norm(s.p(sd+'Hand')-T)
        v=s.p(sd+'Hand')-s.p(sd+'ForeArm');v/=np.linalg.norm(v);h=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');c=np.array([-z*.1,.25,1.]);c/=np.linalg.norm(c);s.obr(sd+'Hand',mr(h,v*(1-ch)+c*ch))
        u=s.p(sd+'HandIndex1')-s.p(sd+'HandPinky1');m=s.p(sd+'HandMiddle1')-s.p(sd+'Hand');m/=np.linalg.norm(m);nn=np.cross(m,u)*z;nn/=np.linalg.norm(nn);up=np.array([0,1.,0]);up-=m*(up@m);up/=np.linalg.norm(up)
        if nn@s_up(s,sd,z)<0: nn=-nn
        s.obr(sd+'Hand',Ro.from_rotvec(Ro.from_matrix(mr(nn,up)).as_rotvec()*ch).as_matrix())
        ax=s.p(sd+'HandPinky1')-s.p(sd+'HandIndex1');ax/=np.linalg.norm(ax)
        for f in ('Index','Middle','Ring','Pinky'):
            for k,w in (('1',20+35*ch),('2',22+38*ch),('3',10+20*ch)): s.obr(sd+'Hand'+f+k,Ro.from_rotvec(ax*np.radians(w*z)).as_matrix())
    s.obr('Neck',rx(-le*.35));s.obr('Head',rx(float(np.interp(p1,[0,.6,1],[-22,-8,0]))-le*.25+14*np.sin(np.pi*p2)));return bl
_grz={}
def s_up(s,sd,z):
    """grzbiet dłoni: w pozie T patrzy w górę; bierzemy kierunek z kości"""
    i=s.i[sd+'Hand'];nr=lambda M:M/np.cbrt(np.linalg.det(M));return nr(s.G[i][:3,:3])@np.linalg.inv(nr(s.G0[i][:3,:3]))@np.array([0,1.,0])
def zrob(f,o,nazwa='Plot'):
    s=Post(f);N=int(round(E*FPS))+1;t=np.linspace(0,E,N).astype('<f4');K=[];b=[]
    for x in t: b.append(klatka(s,float(x)));K.append(s.lok())
    print(f.split('/')[-1],N,'klatek, stopa poza zasięgiem maks',round(max(b),3),'w',round(float(t[int(np.argmax(b))]),2))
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
    for k in (sys.argv[1:] or ['Pepula']): zrob('/mnt/user-data/outputs/Import_postacie/Gracz_%s.glb'%k,'/home/claude/wsp/Gracz_%s.glb'%k)
