import cv2

input = "./input.jpg"
output = "./pencil_sketch_v2.jpg"

img = cv2.imread(input)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Invert image
inv = 255 - gray

# Blur inverted image
blur = cv2.GaussianBlur(inv, (21, 21), 0)

# Invert blurred image
inv_blur = 255 - blur

# Pencil sketch using dodge blend
sketch = cv2.divide(gray, inv_blur, scale=256.0)

cv2.imwrite(output, sketch)

print("Done.")