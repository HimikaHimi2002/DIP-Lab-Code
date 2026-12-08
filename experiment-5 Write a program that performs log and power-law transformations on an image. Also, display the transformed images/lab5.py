import cv2
import numpy as np

image_path = r'D:\Study\Academic\eight semester\butterfly.jpg'

original_image = cv2.imread(image_path)
image = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
if original_image is None:
    print("Error: Image not found or cannot be opened.")
    exit()

# Log Transformation Formula: s = c * log(1 + r)

image_float = image.astype(np.float32)
c_log = 255 / np.log(1 + np.max(image_float))
log_transformed = c_log * np.log(1 + image_float)
log_transformed = np.clip(log_transformed, 0, 255).astype(np.uint8)

# Power-Law (Gamma) Transformation Formula: s = c * (r / 255)^gamma * 255
gamma = 0.5
c_gamma = 255 / (255 ** gamma)
power_law_transformed = c_gamma * ( image.astype(np.float32) ** gamma)
power_law_transformed = np.clip(power_law_transformed, 0, 255).astype(np.uint8)

cv2.imshow("Original Image", original_image)
cv2.imshow("Log Transformed Image", log_transformed)
cv2.imshow(f"Power-Law (Gamma={gamma}) Image",power_law_transformed)

print("Press any key inside the window to close...")
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('log_transformed.png', log_transformed)
cv2.imwrite(f'powerlaw_gamma_{gamma}.png',power_law_transformed)

print("Log transformed image saved as 'log_transformed.png'")
print(f"Power-law (gamma={gamma}) image saved as "
 f"'powerlaw_gamma_{gamma}.png'")
