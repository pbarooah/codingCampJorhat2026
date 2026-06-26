import cv2
im  = cv2.imread("./Downloads/pixelated_girl.jpg")    
print(im.shape)
image_gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
print(image_gray[0,0])
print(image_gray[0:1,0])
print(image_gray[0:,0])
