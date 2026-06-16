import cv2 as cv

img = cv.imread('image.png')
cv.imshow('PowerRanger',img)

# converting to grayscale image

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('gray',gray)

# Blur 
blur=cv.GaussianBlur(img, (11,13),cv.BORDER_DEFAULT)
cv.imshow('Blur',blur)

# CANNY
canny = cv.Canny(img,125,175)
cv.imshow('Canny Edges',canny)

#blur
dilated = cv.dilate(canny,(7,7), iterations=3)
cv.imshow('Dilated',dilated)

# eroded

eroded=cv.erode(dilated,(7,7),iterations=3)
cv.imshow('Eroded',eroded)

cv.waitKey(0)