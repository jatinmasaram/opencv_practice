import cv2 as cv


# img=cv.imread('image.png')

# cv.imshow('Powerranger',img)

# cv.waitKey(0)



def rescaleFrame(frame , scale = 0.75):
    #works for images , videos and live videos
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)

    dimensions = (width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA) ## inter_area prevents image to get blurred

def changeRes(width,height):
    #works only for live videos
    capture.set(3,width)
    capture.set(4,height)



capture = cv.VideoCapture(0)
while True:
    isTrue, frame = capture.read()  # reads every video frame
    frame_resized = rescaleFrame(frame)

    cv.imshow('Jatin', frame) #  normal one
    cv.imshow('JatinResized', frame_resized)   # resized shorter one 

    if cv.waitKey(20)  & 0xFF == ord('d'):  # waits for 20ms and checks if 'd' is pressed 
        break

capture.release()
cv.destroyAllWindows()