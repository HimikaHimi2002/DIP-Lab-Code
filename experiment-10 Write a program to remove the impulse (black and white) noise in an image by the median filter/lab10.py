import cv2
import numpy as np

image = cv2.imread(r'D:\Study\Academic\eight semester\butterfly.jpg', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Image not found!")
    exit()

# Adding random Gaussian noise
noisy = image.copy()
prob = 0.2

white_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[white_mask] = 255

black_mask = np.random.rand(*image.shape) < (prob / 2)
noisy[black_mask] = 0

filtered = cv2.medianBlur(noisy, 5)

cv2.imshow("Original Image", image)
cv2.imshow("Noisy Image (salt & paper)", noisy)
cv2.imshow("Noise-Removed Image(median filter)", filtered)

cv2.waitKey(0)
cv2.destroyAllWindows()
