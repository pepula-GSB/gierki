from zap import *
from PIL import Image,ImageDraw,ImageFont
glb('male_suwaki.glb');T=acc(J['animations'][0]['samplers'][0]['input']).ravel();t=T[len(T)//2]
ch=lambda a,c,t:(lambda p:p-[p[:,0].mean(),p[:,1].min(),0])(skin((U+a*DG+c*DB)[inv],t)[first])
R=[('Oryginał','176 cm',0,0,1),('Trochę grubszy','176 cm, Gruby 0,5',.5,0,1),('Gruby i niski','165 cm, Gruby 1',1,0,165/176),('Sam brzuch','180 cm, Brzuch 0,8',0,.8,180/176),('Chudy i wysoki','195 cm, Gruby -0,3',-.3,0,195/176)]
o=[]
for yaw in (25,75): o.append(np.hstack([gla(ch(a,c,t)*s,FU,yaw,3.15,400,690,40) for _,_,a,c,s in R]))
im=Image.fromarray(np.vstack([np.full((90,2000,3),(236,232,228),np.uint8)]+o)[:,:,::-1].copy());d=ImageDraw.Draw(im);f='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
for i,(n,q,*_) in enumerate(R): d.text((200+400*i,32),n,fill=(40,44,52),font=ImageFont.truetype(f%'-Bold',26),anchor='mm');d.text((200+400*i,66),q,fill=(90,94,102),font=ImageFont.truetype(f%'',21),anchor='mm')
im.save('/mnt/user-data/outputs/Postac_warianty.png')
