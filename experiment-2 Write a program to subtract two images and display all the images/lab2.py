import cv2
import numpy as np

image1 = cv2.imread(r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_flying_blue_sky.png")
image2 = cv2.imread(r"C:\Users\Ishrat Himika\Downloads\bangladesh_flag_no_background.png")

# Check BEFORE doing anything else with the images
if image1 is None or image2 is None:
    print("Error: One or both images not found.")
    exit()

# Now it's safe to resize
image1 = cv2.resize(image1, (400, 300))
image2 = cv2.resize(image2, (400, 300))

subtracted = cv2.subtract(image1, image2)

cv2.imshow("Image 1", image1)
cv2.imshow("Image 2", image2)
cv2.imshow("Subtracted Image", subtracted)

cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("subtracted_image.jpg", subtracted)
