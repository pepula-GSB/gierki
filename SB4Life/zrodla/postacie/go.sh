cd /home/claude/post; python3 -c "
import sys;sys.path.insert(0,'/home/claude/post');import runpy;runpy.run_path('/home/claude/post/akt.py',run_name='__main__')" && cd ../t && timeout 200 node pz.js '{"a":[null,[0,1.1,4.6],[0,0.95,0]],"b":[2.0,[2.2,1.3,3.8],[0,0.9,0]],"c":[2.0,[-2.6,1.3,3.6],[0,0.9,0]],"f":[null,[0,1.72,1.15],[0,1.71,0]],"g":[null,[0.75,1.74,0.85],[0,1.71,0]],"h":[null,[1.6,1.95,-1.3],[0,1.71,0]]}' && cd ../post && python3 -c "
import cv2,numpy as np
r=lambda k:cv2.imread('z_'+k+'.png')
cv2.imwrite('z1.jpg',np.vstack([np.hstack([r(k) for k in 'abc']),np.hstack([r(k) for k in 'fgh'])]))"
