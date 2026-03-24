import cv2
from numpy.ma.core import shape

path = "Resources/macaw.png"
img = cv2.imread(path)
print(img.shape) #for printing the size(resolution of the image)

width,height = 600, 600
imgResize = cv2.resize(img,(width,height))
print(imgResize.shape)

imgCropped = img[300:540,0:900]

cv2.imshow("Macaw",img)
#cv2.imshow("Macaw Resized",imgResize)
cv2.imshow("Macaw Cropped", imgCropped)

cv2.waitKey(0)