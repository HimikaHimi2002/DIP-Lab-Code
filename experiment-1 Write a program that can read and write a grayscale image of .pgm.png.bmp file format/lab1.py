import cv2
import numpy as np

input_image_path = r'D:\Study\Academic\eight semester\butterfly.jpg'
original_image = cv2.imread(input_image_path)
if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

print("Image Loaded Successfully!")
print(f"Image shape: {original_image.shape}")
print(f"Image data type: {original_image.dtype}")


gray_image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Original Image", original_image)
cv2.imshow("Grayscale Image", gray_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

output_image_path = 'output_image_exp1.png'
cv2.imwrite(output_image_path, gray_image)

print(f"Image saved successfully as {output_image_path}")