
# import the necessary packages
import sys
import cv2

fileName = 'test.jpg'
if len(sys.argv) > 1:
    fileName = sys.argv[1]

camera = cv2.VideoCapture(0)
_, image = camera.read()

print('Writing file ' + fileName + ', shape: ' + str(image.shape))
cv2.imwrite(fileName, image)
