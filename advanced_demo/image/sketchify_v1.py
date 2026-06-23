import cv2

# Input and output filenames
input_file = "./input.jpg"
output_file = "./pencil_sketch_v1.jpg"

# Read image
img = cv2.imread(input_file)

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Reduce noise
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Detect edges
edges = cv2.Canny(blurred, threshold1=20, threshold2=100)

# Invert so lines are black on white background
sketch = cv2.bitwise_not(edges)

# Save result
cv2.imwrite(output_file, sketch)

print(f"Sketch saved as {output_file}")