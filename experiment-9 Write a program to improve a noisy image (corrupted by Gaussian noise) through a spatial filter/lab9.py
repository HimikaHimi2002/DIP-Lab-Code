import cv2
import numpy as np

image = cv2.imread(r'D:\Study\Academic\eight semester\butterfly.jpg', cv2.IMREAD_COLOR)

if image is None:
    print("Error: Image not found!")
    exit()

# Adding random Gaussian noise

noise = np.random.normal(0, 25, image.shape).astype(np.float32)
noisy = image.astype(np.float32) + noise
noisy = np.clip(noisy, 0, 255).astype(np.uint8)

# Applying spatial (mean) filter to reduce noise

filtered = cv2.blur(noisy, (5, 5))

cv2.imshow("Original Colour Image", image)
cv2.imshow("Noisy Colour Image", noisy)
cv2.imshow("Noise-Removed Colour Image", filtered)

cv2.waitKey(0)
cv2.destroyAllWindows()