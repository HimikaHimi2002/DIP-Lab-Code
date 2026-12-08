import cv2
import numpy as np

image_path = r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png"
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
 print("Error: Image not found or cannot be opened.")
 exit()

negative_image = 255 - image
# n-th Root Transformation Formula: s = c * (r ^ (1/n))
n = 3
c = 255 / (255 ** (1 / n)) # Normalization constant
nth_root_image = c * (image.astype(np.float32) ** (1 / n))
nth_root_image = np.clip(nth_root_image, 0, 255).astype(np.uint8)

cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Digital Negative", cv2.WINDOW_NORMAL)
cv2.namedWindow(f"{n}th Root Image", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Image", 400, 300)
cv2.resizeWindow("Digital Negative", 400, 300)
cv2.resizeWindow(f"{n}th Root Image", 400, 300)

cv2.imshow("Original Image", image)
cv2.imshow("Digital Negative", negative_image)
cv2.imshow(f"{n}th Root Image", nth_root_image)


print("Press any key inside the window to close all images...")
cv2.waitKey(0)

cv2.destroyAllWindows()
cv2.imwrite('negative_image.png', negative_image)
cv2.imwrite(f'nth_root_image_n{n}.png', nth_root_image)
print("Digital Negative saved as 'negative_image.png'")
print(f"{n}th Root Image saved as 'nth_root_image_n{n}.png'")
