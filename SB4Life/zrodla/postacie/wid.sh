cd /home/claude/t && timeout 250 node pz2.js '{"a":[null,[0,1.1,4.8],[0,0.98,0]],"b":[2.0,[3.6,1.2,2.6],[0,0.95,0]],"c":[2.0,[-2.2,1.3,3.9],[0,0.95,0]],"f":[null,[0,1.73,0.95],[0,1.735,0]],"g":[null,[0.62,1.75,0.75],[0,1.735,0]],"h":[null,[-0.7,1.8,-0.75],[0,1.735,0]]}' $1 && cd ../post && python3 -c "
import cv2,numpy as np
r=lambda k:cv2.imread('z_'+k+'.png')
cv2.imwrite('z1.jpg',np.vstack([np.hstack([r(k) for k in 'abc']),np.hstack([r(k) for k in 'fgh'])]))"
