import cv2
import numpy as np

image1 = cv2.imread(r"D:\Study\Academic\eight semester\butterfly.jpg")
image2 = cv2.imread(r"D:\Study\Academic\eight semester\butterfly-rm.png")

# Check BEFORE doing anything else with the images
if image1 is None or image2 is None:
    print("Error: One or both images not found.")
    exit()

# Now it's safe to resize
image1 = cv2.resize(image1, (1000, 667))
image2 = cv2.resize(image2, (1000, 667))

subtracted = cv2.subtract(image1, image2)

cv2.imshow("Image 1", image1)
cv2.imshow("Image 2", image2)
cv2.imshow("Subtracted Image", subtracted)

cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("subtracted_image.jpg", subtracted)
