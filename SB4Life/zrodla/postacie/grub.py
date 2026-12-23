import sys;sys.path.insert(0,'/home/claude/post')
from lib import *
U,inv=np.unique(np.round(V,3),axis=0,return_inverse=True);inv=inv.ravel();n=len(U);FU=inv[F]
E=np.unique(np.sort(np.concatenate([FU[:,[0,1]],FU[:,[1,2]],FU[:,[2,0]]]),1),axis=0);E=E[E[:,0]!=E[:,1]]
first=np.zeros(n,int);first[inv]=np.arange(len(V));wu=lambda *k:wg(*k)[first]
deg=np.bincount(E.ravel(),minlength=n)
def lap(D,it,l=.6):
    for _ in range(it):
        S=np.zeros_like(D);np.add.at(S,E[:,0],D[E[:,1]]);np.add.at(S,E[:,1],D[E[:,0]]);D=D+(S/np.maximum(deg,1)[:,None]-D)*l
    return D
def norm(P):
    c=np.cross(P[FU[:,1]]-P[FU[:,0]],P[FU[:,2]]-P[FU[:,0]]);M=np.zeros((n,3))
    for k in range(3): np.add.at(M,FU[:,k],c)
    return M/(np.linalg.norm(M,axis=1,keepdims=True)+1e-9)
x,y,z=U.T;G=lambda v,m,s:np.exp(-((v-m)/s)**2/2);u=lambda d:d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6);st=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
tw=wu('Hips','Spine','Spine1','Spine2','LeftShoulder','RightShoulder');side=np.sign(x)
r=u(np.c_[x,0*x,(z+1)*1.25]);fr=np.clip(r[:,2],0,1);bk=np.clip(-r[:,2],0,1);sd=np.abs(r[:,0])
def brzuch(a=1.): return (tw*(G(y,111,13)*(15*fr**1.3+4*sd)))[:,None]*a*u(np.c_[r[:,0]*.75,-.10*fr,r[:,2]])
def caly():
    D=(tw*(G(y,108,14)*(9*fr+7*sd+3.5*bk)+G(y,131,9)*(6*fr+1.5*sd+3*bk)+G(y,96,9)*(2*fr+6*sd+6*bk)))[:,None]*r
    for s,A,K,S_,T_ in ((1,'LeftUpLeg','LeftLeg','LeftFoot','LeftToeBase'),(-1,'RightUpLeg','RightLeg','RightFoot','RightToeBase')):
        t=np.clip((98-y)/88,0,1);cx=s*(8+4*t);d=u(np.c_[x-cx,0*x,z+2]);inn=np.clip(-d[:,0]*s,0,1);am=(6.2*(1-t)**.8+2.0)*(1-.55*inn)
        D+=(wu(A)*am+wu(K)*am+wu(S_)*.7)[:,None]*d
        a=('Left' if s>0 else 'Right');ax=np.abs(x);d=u(np.c_[0*x,y-141.5,z+3.5]);am=(3.4*(1-st(ax,24,62))+1.4)*(.35+.65*st(ax,14,32)*np.clip(d[:,1],0,1)+.65*(1-np.clip(d[:,1],0,1)))
        D+=((wu(a+'Arm')*am+wu(a+'ForeArm')*am)*(1-.35*np.clip(d[:,1],0,1)))[:,None]*d
    D[:,1]+=2.1*G(np.abs(x),15,10)*st(y,138,147)*(1-wu('Head'))
    hn=np.array([k for k in NM if 'Hand' in k]);D+=(wu(*hn)*.35)[:,None]*norm(U)
    d=u(np.c_[x,0*x,z+2]);D+=(wu('Neck')*3.2+wu('Head')*(2.4*G(y,155,6)+.5))[:,None]*d
    D[:,2]+=wu('Head','Neck')*np.clip(d[:,2],0,1)*2.0*G(y,152,4)
    return D
DG=lap(caly(),26)+lap(brzuch(.55),14);DB=lap(brzuch(),14)
for D in (DG,DB): D[:,1]*=np.where(U[:,1]<3,0,1)
N0=norm(U)
if __name__=='__main__':
    K=[rend((U+a*DG+c*DB),FU,yy,w=300 if yy else 700,h=700) for a,c in ((0,0),(.5,0),(1,0),(0,1),(-.3,0)) for yy in (0,90)]
    cv2.imwrite('g.jpg',np.vstack([np.hstack([K[2*i],K[2*i+1]]) for i in range(5)])[:,:])
