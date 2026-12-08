import cv2
import numpy as np

image_path = r'D:\Study\Academic\eight semester\butterfly.jpg'

original_image = cv2.imread(image_path)
image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

blurred = cv2.GaussianBlur(image, (5, 5), 0)

laplacian = cv2.Laplacian(blurred, cv2.CV_64F)

laplacian_abs = cv2.convertScaleAbs(laplacian)

cv2.imshow("Original Image", original_image)
cv2.imshow("Laplacian of Gaussian (Edge Detected)", laplacian_abs)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('laplacian_gaussian_edges.png', laplacian_abs)

print("Edge-detected image saved as 'laplacian_gaussian_edges.png'")
