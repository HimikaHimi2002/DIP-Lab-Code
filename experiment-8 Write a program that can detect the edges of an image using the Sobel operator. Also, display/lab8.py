import cv2
import numpy as np

image_path = r'D:\Study\Academic\eight semester\butterfly.jpg'

original_image = cv2.imread(image_path)
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

sobel_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
sobel_magnitude = cv2.magnitude(sobel_x.astype(np.float32),sobel_y.astype(np.float32))

sobel_edges = cv2.convertScaleAbs(sobel_magnitude)

cv2.imshow("Original Image", original_image)
cv2.imshow("Sobel Edge Detected Image", sobel_edges)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('sobel_edges.png', sobel_edges)

print("Sobel edge-detected image saved as 'sobel_edges.png'")
