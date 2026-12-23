cd /home/claude/post; python3 siad.py $K || exit 1
cd ../t
for k in ${K:-sordyl kamyk bastula}; do timeout 250 node pz3.js "{\"${k}1\":[0.5,[2.6,0.7,3.4],[0,-0.05,0]],\"${k}2\":[2.5,[0,0.4,4.3],[0,-0.05,0]],\"${k}3\":[1.2,[-3.9,0.5,0.9],[0,-0.05,0]]}" ${k}_s; done
cd ../post; python3 -c "
import cv2,numpy as np
cv2.imwrite('z5.jpg',np.vstack([np.hstack([cv2.imread('z_%s%d.png'%(k,i)) for i in (1,2,3)]) for k in '${K:-sordyl kamyk bastula}'.split()]))"
