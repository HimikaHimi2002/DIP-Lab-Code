import cv2

image = cv2.imread(r'D:\Study\Academic\eight semester\butterfly.jpg', cv2.IMREAD_COLOR)

if image is None:
    print("Error: Image not found!")
    exit()

# Convert original colour image to grayscale

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Applying thresholding
# Any pixel value > 127 becomes 255 (white), others become 0

_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

cv2.imshow("Original Colour Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Binary Image", binary)

cv2.waitKey(0)
cv2.destroyAllWindows()