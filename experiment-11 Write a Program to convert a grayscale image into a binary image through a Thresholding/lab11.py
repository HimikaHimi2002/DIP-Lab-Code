import cv2

image = cv2.imread(r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png", cv2.IMREAD_COLOR)

if image is None:
    print("Error: Image not found!")
    exit()

# Convert original colour image to grayscale

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Applying thresholding
# Any pixel value > 127 becomes 255 (white), others become 0

_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Display images with fixed window size

cv2.namedWindow("Original Colour Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Grayscale Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Binary Image", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Colour Image", 500, 400)
cv2.resizeWindow("Grayscale Image", 500, 400)
cv2.resizeWindow("Binary Image", 500, 400)

cv2.imshow("Original Colour Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Binary Image", binary)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()
