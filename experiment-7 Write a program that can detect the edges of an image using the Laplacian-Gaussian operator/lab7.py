import cv2
import numpy as np

image_path = r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png"

original_image = cv2.imread(image_path)

if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)

blurred = cv2.GaussianBlur(image, (5, 5), 0)

laplacian = cv2.Laplacian(blurred, cv2.CV_64F)

laplacian_abs = cv2.convertScaleAbs(laplacian)

# Display images with fixed window size
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.namedWindow("Laplacian of Gaussian (Edge Detected)", cv2.WINDOW_NORMAL)

cv2.resizeWindow("Original Image", 500, 400)
cv2.resizeWindow("Laplacian of Gaussian (Edge Detected)", 500, 400)

cv2.imshow("Original Image", original_image)
cv2.imshow("Laplacian of Gaussian (Edge Detected)", laplacian_abs)

print("Press any key inside the window to close...")

cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('laplacian_gaussian_edges.png', laplacian_abs)

print("Edge-detected image saved as 'laplacian_gaussian_edges.png'")
