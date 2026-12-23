from grub import *
hw=wu('Head','HeadTop_End');m=hw>.5;print('head v',m.sum(),'bounds',U[m].min(0).round(1),U[m].max(0).round(1))
for yy in range(144,177,3):
    s=(abs(y-yy)<1.2)&(abs(x)<20)&(wu('LeftArm','RightArm')<.2)
    if s.any(): print(yy,s.sum(),'x',x[s].max().round(1),'z',z[s].min().round(1),z[s].max().round(1))
uv=acc(at['TEXCOORD_0']);print('uv',uv.min(0),uv.max(0))
im=np.zeros((1024,1024),np.uint8)
for t in F: 
    a=np.zeros_like(im);
cnt=np.zeros((512,512),np.int32)
for t in F[::1]:
    a=np.zeros((512,512),np.uint8);cv2.fillConvexPoly(a,(uv[t]*512).astype(np.int32),1);cnt+=a
print('pokrycie',(cnt>0).mean(),'nakladki',(cnt>2).sum()/(cnt>0).sum())
print('krocze y',y[(abs(x)<.6)&(y>60)&(y<110)].min(),'nadg x',P0[NM.index('LeftHand')])
