import cv2
import numpy as np

image = cv2.imread(r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png", cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Image not found!")
    exit()

# Adding random Salt and Pepper noise

noisy = image.copy()
prob = 0.2

white_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[white_mask] = 255

black_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[black_mask] = 0

# Applying Median Filter to remove noise

filtered = cv2.medianBlur(noisy, 5)

# Display images with fixed window size

cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noisy Image (salt & pepper)", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noise-Removed Image (median filter)", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Image", 400, 300)
cv2.resizeWindow("Noisy Image (salt & pepper)", 400, 300)
cv2.resizeWindow("Noise-Removed Image (median filter)", 400, 300)

cv2.imshow("Original Image", image)
cv2.imshow("Noisy Image (salt & pepper)", noisy)
cv2.imshow("Noise-Removed Image (median filter)", filtered)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()
