import cv2 as cv
import numpy as np

img = np.zeros((500,500,3),dtype = 'uint8')
cv.imshow('blank',img)

# 1) paint the page with colour
# paints whole 
# img[:] = 0,0,255
# cv.imshow('RED',img)

# paints only specific portion according to dimensions it has mentioned
# img[200:300,300:500] = 0,0,255
# cv.imshow('red',img)
# cv.waitKey(0)


# draw rectangle
# cv.rectangle(img, (0,0),(img.shape[1]//2,img.shape[0]//2),(0,0,255),thickness=2)  # thickness = -1 will fill the rectangle with colour
# cv.imshow('rectangle',img)

# cv.circle(img, (img.shape[1]//2,img.shape[0]//2),55,(0,0,255),thickness = -1)
# cv.imshow('circle',img)

# # line
# cv.line(img, (200,200), (240,500),(255,255,100),thickness=2)
# cv.imshow('line',img)

# text
cv.putText(img, 'Jatin Got 15 lakhs per month job, hes wealthy , happy', (0,225), cv.FONT_HERSHEY_TRIPLEX , 1.0, (0,0,255), 1)
cv.imshow('text',img)
cv.waitKey(0)