# Płotki z siatki jako moduły: słupek + 3 druty + siatka w jednej siatce 3D, każdy segment osobno na mapie.
# Moduł: 2,5 m szerokości, 1,25 m wysokości (2:1). Wzór siatki wycięty z modelu „Chain Link Fence” (Natisis94, CC BY 4.0).
import numpy as np, trimesh
from PIL import Image
W,H=2.5,1.25;S=.2
_K=np.load('siatka_model.npz')['kafel']
def _mat():
    a=Image.fromarray(np.dstack([np.full(_K.shape,v,np.uint8) for v in (16,16,17)]+[_K]),'RGBA')
    m=trimesh.visual.material.PBRMaterial(name='M_Plot_siatka',baseColorTexture=a,metallicFactor=0.,roughnessFactor=.6,alphaMode='MASK',alphaCutoff=.4,doubleSided=True)
    c=trimesh.visual.material.PBRMaterial(name='M_Plot_czarny',baseColorFactor=[2,2,2,255],metallicFactor=.3,roughnessFactor=.5);return m,c
def nazwa(k): return 'Plot_siatka_rowny' if k==0 else 'Plot_siatka_%s_%02d'%('w_gore' if k>0 else 'w_dol',abs(k))
def _cyl(p,q,r,s):
    m=trimesh.creation.cylinder(radius=r,segment=[p,q],sections=s);return m.vertices[m.faces]
def bryla(k):
    """trójkąty słupka i drutów oraz siatki (x wzdłuż, y w bok, z w górę); k – spadek w %"""
    g=k/100;T=[_cyl([0,0,-.35],[0,0,H+.1],.035,8)]
    if k is not None:
        for h in (.1,.65,H): T.append(_cyl([0,0,h],[W,0,W*g+h],.008,5))
    return np.concatenate(T),np.array([[[0,0,.03],[W,0,W*g+.03],[W,0,W*g+H]],[[0,0,.03],[W,0,W*g+H],[0,0,H]]])
def slupek(): return _cyl([0,0,-.35],[0,0,H+.1],.035,8)
RT=np.array([[1,0,0],[0,0,1],[0,-1,0]])
def _m(T,uv,mat):
    t=trimesh.Trimesh(T.reshape(-1,3)@RT.T,np.arange(len(T)*3).reshape(-1,3),process=False);t.visual=trimesh.visual.TextureVisuals(uv=uv,material=mat);t.vertex_normals;return t
def moduly(KL):
    ms,mc=_mat();o=[]
    for k in KL:
        a,b=bryla(k);o+=[(nazwa(k)+'|c',_m(a,a.reshape(-1,3)[:,[0,2]],mc)),(nazwa(k)+'|s',_m(b,b.reshape(-1,3)[:,[0,2]]/S,ms))]
    s=slupek();return o+[('Plot_slupek|c',_m(s,s.reshape(-1,3)[:,[0,2]],mc))]
def ustaw(SEG):
    """SEG: [(nr, lewy dół, prawy dół, wysokość)] w świecie (wschód, północ, góra) -> lista miejsc, spadki"""
    M=[];KL={0};L=set();cnt={};key=lambda p:(round(p[0]*5),round(p[1]*5))
    for nr,a,b,h in SEG: L.add(key(a))
    for nr,a,b,h in SEG:
        d=b-a;l=np.hypot(*d[:2]);s,t=l/W,h/H;k=int(round(d[2]/(W*t)*100/2))*2;k=max(-30,min(30,k));KL.add(k);cnt[nr]=cnt.get(nr,0)+1
        r=float(np.degrees(np.arctan2(-d[1],d[0])));M.append(dict(n='Plot_%03d_%02d'%(nr,cnt[nr]),m=nazwa(k),x=a[0],y=-a[1],z=a[2],r=round(r,2),s=round(float(s),3),t=round(float(t),3)))
    for nr,a,b,h in SEG:
        if not any((key(b)[0]+i,key(b)[1]+j) in L for i in (-1,0,1) for j in (-1,0,1)): cnt[nr]+=1;M.append(dict(n='Plot_%03d_%02d_slupek'%(nr,cnt[nr]),m='Plot_slupek',x=b[0],y=-b[1],z=b[2],r=0.,s=1.,t=round(h/H,3)))
    return M,sorted(KL)
def podglad(M):
    """do podglądu: (trójkąty czarne, trójkąty siatki) w świecie"""
    C=[];Sx=[]
    for p in M:
        a=np.radians(-p['r']);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);f=lambda T:(T*[p['s'],p['s'],p['t']])@R.T+[p['x'],-p['y'],p['z']]
        if p['m']=='Plot_slupek': C.append(f(slupek()));continue
        k=0 if p['m'].endswith('rowny') else int(p['m'][-2:])*(1 if 'gore' in p['m'] else -1);c,s=bryla(k);C.append(f(c));Sx.append(f(s))
    return np.concatenate(C),np.concatenate(Sx)
