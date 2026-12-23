# auta do podglądu 3D (te same miejsca co w sb4life_auto.py); bryły z /home/claude/auto/*.pkl
import math,numpy as np,base64,pickle
AUTA=[('bastillo',(-1210.1,-2082.1,121.0),66.92,(.004,.004,.005)),('pepulot',(2564.4,-3120.1,162.0),132.32,None)]
def dane():
    out={}
    for nm,UE,YAW,lak in AUTA:
        D=pickle.load(open('/home/claude/auto/%s.pkl'%nm,'rb'));c,s=math.cos(math.radians(YAW)),math.sin(math.radians(YAW))
        def wrzuc(M,przes=(0,0,0),obrot=False):
            for mat,L in M.items():
                T=np.vstack([P[F].reshape(-1,3) for P,F in L]).copy()
                if obrot: T[:,:2]*=-1
                T+=przes;f,l,z=T.T
                X=UE[0]+f*c+l*s;Y=UE[1]+f*s-l*c;tri=np.c_[X/100,(UE[2]+z)/100,Y/100]
                kol=(np.array(lak if (mat=='Lakier' and lak) else D['KOL'][mat][0])**(1/2.2)).round(3).tolist();key='Auto_%s_%s'%(nm,mat)
                out.setdefault(key,dict(c=kol,v=[]))['v'].append(tri)
        wrzuc(D['MAT'])
        for p,ob in D['KO']: wrzuc(D['KOLO'],p,ob)
    return {k:dict(c=v['c'],v=base64.b64encode(np.round(np.vstack(v['v'])*100).astype('<i2').tobytes()).decode()) for k,v in out.items()}
