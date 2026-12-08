import cv2
import numpy as np

image_path = r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png"
original_image =cv2.imread(image_path)
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

mean = 0
stddev = 25

gaussian_noise = np.random.normal(mean, stddev, image.shape).astype(np.float32)

noisy_image = image.astype(np.float32) + gaussian_noise
noisy_image = np.clip(noisy_image, 0, 255).astype(np.uint8)

cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Gray Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Noisy Image", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Image", 400, 300)
cv2.resizeWindow("Gray Image", 400, 300)
cv2.resizeWindow("Noisy Image", 400, 300)

cv2.imshow("Original Image", original_image)
cv2.imshow("Gray Image", image)
cv2.imshow("Noisy Image", noisy_image)

print("Press any key inside the image window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('noisy_image.png', noisy_image)

print("Noisy image saved as 'noisy_image.png'")

