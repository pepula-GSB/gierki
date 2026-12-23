cd /home/claude/post; python3 $2.py bez && cd ../t && timeout 250 node pz2.js '{"a":[null,[0,1.1,4.6],[0,0.95,0]],"b":[2.0,[3.6,1.2,2.6],[0,0.9,0]],"c":[2.0,[-2.2,1.3,3.9],[0,0.9,0]],"f":[null,[0,1.69,1.15],[0,1.67,0]],"g":[null,[0.75,1.71,0.85],[0,1.67,0]],"h":[2.0,[-1.6,1.4,-4.0],[0,0.9,0]]}' $1 && cd ../post && python3 -c "
import cv2,numpy as np
r=lambda k:cv2.imread('z_'+k+'.png')
cv2.imwrite('z1.jpg',np.vstack([np.hstack([r(k) for k in 'abc']),np.hstack([r(k) for k in 'fgh'])]))"
