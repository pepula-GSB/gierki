"""Generate articulated DS meshes in track units. +Z is the face, Y up."""
from math import sin,cos,pi,sqrt
from pathlib import Path
import struct
import numpy as np
out=Path(__file__).resolve().parents[1]/'assets'
ink='15132d'; white='fff9ed'; cyan='15ecfa'; gold='ffbf13'; purple='9635fa'; pink='fc147c'; peach='ffaf72'; tan='ffe2a1'; navy='142150'
def rgb(h,f=1):
 return sum(min(31,round(int(h[i:i+2],16)*f/8.2))<<(5*j) for j,i in enumerate((0,2,4)))
def unit(a):return a/np.linalg.norm(a)
def face(points,col,tex=False):
 a,b,c,d=[np.array(p[:3]) for p in points]
 normal=np.cross(c-a,d-b)
 if np.linalg.norm(normal)<.01:return
 light=.82+.17*np.dot(unit(normal),[-.47,.82,.22])
 polys.append(struct.pack('<H',rgb(col,light))+b''.join(struct.pack('<hhhBB',*(round(z) for z in p)) for p in points))
def rings(rows,n,cols,tex=False):
 # Horizontal cross-sections, specified from bottom to top.
 def v(row,i):
  x,y,z,w,d=row[:5];a=i*2*pi/n-pi
  return (x+w*sin(a),y,z+d*cos(a),round(i*63/n) if tex else 0,row[5] if tex else 0)
 for j,(a,b) in enumerate(zip(rows,rows[1:])):
  for i in range(n):
   face([v(a,i),v(a,i+1),v(b,i+1),v(b,i)],cols[j] if type(cols)==list else cols)
def blob(x,y,z,w,h,d,col,n=6):
 rings([(x,y-h,z,0,0),(x,y-h*.35,z,w,d),(x,y+h*.38,z,w,d),(x,y+h,z,0,0)],n,col)
def tube(path,n,colors):
 # Parallel transport the section axes through bends in the tail.
 old=None; last=None
 for j,row in enumerate(path):
  v=np.array(row[:3]);axis=unit(np.array(path[min(j+1,len(path)-1)][:3])-path[max(j-1,0)][:3])
  if old is None:old=np.eye(3)[np.argmin(abs(axis))]
  u=unit(old-axis*np.dot(old,axis));old=u;w=np.cross(u,axis)
  ring=[(*list(v+row[3]*(cos(i*2*pi/n)*u+sin(i*2*pi/n)*w)),0,0) for i in range(n)]
  if last:
   for i in range(n):
    face([last[i-1],last[i],ring[i],ring[i-1]],colors[j-1] if type(colors)==list else colors)
  last=ring
def part(pivot):
 global polys
 polys=[];parts.append((pivot,polys))
def model(k,low):
 global parts
 parts=[]
 fur=['a2ec12','e75a14','75371f','f5a13e'][k];stripe=[purple,pink,gold,'ff333b'][k];shirt=['dff533','00cbd9','147bff','e92040'][k]
 n=4 if low else 6
 part((0,140,0))
 # UV head. Goggles wrap around the skull.
 w=[81,71,68,65][k];h=[56,63,64,59][k];y=169
 rows=[(-1,0,63),(-.78,.71,54),(-.26,1,39),(.26,1,24),(.69,.85,12),(.94,.53,4),(1,0,0)]
 if low:rows=rows[:1]+rows[1:4]+rows[-2:]
 rings([(0,y+t*h,-6+t*7,w*r,60*r,uv) for t,r,uv in rows],8 if low else 12,white,True)
 part((0,140,0))
 if k==0:
  tube([(0,198,-22,27),(0,234,-36,27),(0,247,-60,18),(0,262,-94,0)],n,[fur,'008f73',fur])
  if not low:
   for s in [-1,1]:
    blob(s*68,168,4,16,24,17,'33aa30',5)
 elif k==1:
  for s in [-1,1]:
   tube([(s*43,194,-6,25),(s*61,228,-15,21),(s*70,258,-19,0)],n,[fur,'a13713'])
   if not low:
    tube([(s*54,209,8,11),(s*66,244,-4,0)],4,'ff9b7c')
    tube([(s*38,143,24,19),(s*91,151,7,0)],5,'fff1c8')
    blob(s*22,227,29,22,18,15,cyan,5)
  blob(0,151,51,29,12,14,'fff2c9',n)
  blob(0,156,65,9,6,6,ink,5)
  if not low:blob(0,227,29,11,12,16,'039cae',5)
 elif k==3:
  # Tall leaf-shaped ears with dark tips and recessed coral centres.
  for s in (-1,1):
   tube([(s*29,200,-12,16),(s*45,242,-19,20),(s*57,273,-21,12),(s*61,289,-19,0)],n,[fur,fur,'73311f'])
   if not low:
    tube([(s*33,215,3,2),(s*45,241,0,10),(s*56,271,-10,0)],4,'ff886b')
  rings([(0,123,53,0,0),(0,135,56,31,24),(0,151,61,28,26),(0,164,50,0,0)],n+2,'fff0bc')
  blob(0,153,84,15,10,9,ink,n)
  if not low:
   tube([(-17,139,76,1),(0,135,82,2),(19,141,76,1)],4,ink)
   tube([(0,212,1,16),(-5,234,-7,11),(13,245,-17,0)],5,fur)
 else:
  for s in [-1,1]:
   blob(s*68,168,-8,31,34,19,fur,n)
   blob(s*70,168,4,22,25,11,'f49169',n)
  for s in [-1,1]:
   tube([(s*15,213,-5,20),(s*20+7,237,-21,14),(s*24+24,250,-41,0)],n,fur)
  blob(0,146,49,38,21,17,peach,n)
  if not low:
   for s in [-1,1]:blob(s*7,153,65,3,3,2,ink,4)
   tube([(-21,144,61,2),(0,139,67,3),(22,146,61,1)],4,ink)
 part((0,76,0))
 rings([(0,40,-9,0,0),(0,55,-8,36,31),(0,86,0,38,33),(0,115,8,41,33),(0,128,9,24,20)],n+2,[navy,shirt,shirt,stripe])
 if k==0 and not low:
  for side in (-1,1):
   tube([(side*28,73,4,8),(side*28,87,27,6),(side*25,105,14,4)],4,'009874')
 if k==1:
  rings([(0,44,-7,54,49),(0,49,-7,56,49),(0,54,-7,54,47),(0,78,-3,34,31)],n+3,[pink,white,pink])
 if k==2 and not low:
  for s in (-1,1):tube([(s*24,119,1,6),(s*24,78,-31,5),(s*15,66,-34,3)],4,gold)
 for s in (-1,1):
  part((s*37,110,3))
  L=[61,62,81,56][k]
  tube([(s*34,112,4,13),(s*64,110-L*.59,-9,13),(s*73,123-L,17,13),(s*77,120-L,25,16)],n,[fur,fur,stripe])
  blob(s*79,117-L,34,19,19,21,fur if k!=2 else peach,n)
 for s in (-1,1):
  part((s*22,59,-4))
  x=s*28
  if k==3:
   tube([(s*18,66,-10,20),(x,48,13,22),(x,24,-15,11),(x,16,6,12)],n,[fur,fur,white])
   rings([(x,0,21,0,0),(x,4,21,24,51),(x,10,21,25,51),(x,21,19,24,49),(x,30,1,13,20)],n,[navy,cyan,stripe,white])
   continue
  tube([(s*18,64,-6,14),(x,37,4,12),(x,21,-4,14)],n,[navy if k==2 else fur,white])
  rings([(x,0,8,0,0),(x,4,8,24,38),(x,10,9,25,38),(x,22,9,24,34),(x,30,0,14,21)],n,[navy,cyan if k!=2 else gold,white,stripe])
 part((0,67,-28))
 if k==0:
  curve=[(0,66,-24,14),(17,63,-55,16)]
  for i in range(13):
   t=i*pi/5-pi/2;r=50-i*2.7
   curve.append((52+cos(t)*r,110+sin(t)*r,-70-i*2,15-i*.63))
  curve[-1]=(*curve[-1][:3],0)
  tube(curve,4 if low else 6,[fur if j%3 else '009874' for j in range(len(curve)-1)])
 if k==1:
  tube([(0,59,-21,19),(7,60,-62,26),(27,87,-104,37),(46,146,-122,48),(65,199,-106,59),(68,235,-80,48),(59,249,-50,29),(40,252,-20,0)],5 if low else 8,['b7350c',fur,'ef681d',fur,'ff8f2d','fff1ce','fff1ce'])
 if k==3:
  tube([(0,66,-15,23),(0,51,-54,22),(4,43,-96,16),(12,49,-137,10),(21,66,-168,7),(28,85,-186,0)],n,[fur,fur,fur,'fff0bc','73311f'])
 return parts
data=bytearray()
for low in (False,True):
 for k in range(4):
  groups=model(k,low)
  print(k,low,sum(len(g) for p,g in groups))
  for p,g in groups:
   data+=struct.pack('<hhhH',*p,len(g))+b''.join(g)
(out/'crew.bin').write_bytes(data)
