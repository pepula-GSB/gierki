import sys
from PIL import Image
K=sys.argv[2:];I=[Image.open(k+'.png').convert('RGB') for k in K];S=Image.new('RGB',(1800,600*(-(-len(I)//2))))
for i,q in enumerate(I): S.paste(q,(i%2*900,i//2*600))
S.save(sys.argv[1],quality=88)
