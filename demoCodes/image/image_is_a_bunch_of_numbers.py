import numpy as np
import cv2
img = np.array([[64, 128, 64],
               [128, 255, 128],
               [64, 128, 64]],dtype=np.uint8)
cv2.imshow("small image", img)
key = cv2.waitKey(0)
if key==1:
    cv2.destroyAllWindows()



import numpy as np

img = np.array([
    [52, 73, 94, 73, 52],
    [73, 157, 167, 157, 73],
    [53, 20, 167, 20, 53],
    [94, 167, 198, 167, 94],
    [73, 157, 136, 157, 73],    
    [22, 73, 20, 73, 22]
], dtype=np.uint8)
cv2.imshow("a small face-like image", img)
key = cv2.waitKey(0)
if key==1:
    cv2.destroyAllWindows()
