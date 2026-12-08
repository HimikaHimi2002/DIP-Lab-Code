import cv2
import numpy as np

image = cv2.imread(r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png", cv2.IMREAD_COLOR)

if image is None:
    print("Error: Image not found!")
    exit()

# Adding random Gaussian noise

noise = np.random.normal(0, 25, image.shape).astype(np.float32)
noisy = image.astype(np.float32) + noise
noisy = np.clip(noisy, 0, 255).astype(np.uint8)

# Applying spatial (mean) filter to reduce noise

filtered = cv2.blur(noisy, (5, 5))

# Display images with fixed window size

cv2.namedWindow("Original Colour Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noisy Colour Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noise-Removed Colour Image", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Colour Image", 400, 300)
cv2.resizeWindow("Noisy Colour Image", 400, 300)
cv2.resizeWindow("Noise-Removed Colour Image", 400, 300)

cv2.imshow("Original Colour Image", image)
cv2.imshow("Noisy Colour Image", noisy)
cv2.imshow("Noise-Removed Colour Image", filtered)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()
