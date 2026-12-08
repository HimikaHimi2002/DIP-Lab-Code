import cv2
import numpy as np

image_path = r'D:\Study\Academic\eight semester\butterfly.jpg'

image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if image is None:
  print("Error: Image not found or cannot be opened.")
  exit()

# Histogram Stretching (Contrast Stretching) Formula: s = ((r - min) / (max - min)) * 255

r_min = np.min(image)
r_max = np.max(image)

stretched = ((image - r_min) / (r_max - r_min)) * 255
stretched = np.clip(stretched, 0, 255).astype(np.uint8)

equalized = cv2.equalizeHist(image)

cv2.imshow("Original Low-Contrast Image", image)
cv2.imshow("Histogram Stretched Image", stretched)
cv2.imshow("Histogram Equalized Image", equalized)

print("Press any key inside the window to close...")
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('stretched_image.png', stretched)
cv2.imwrite('equalized_image.png', equalized)

print("Histogram stretching done and saved as 'stretched_image.png'")
print("Histogram equalization done and saved as 'equalized_image.png'")

