import cv2
#Adding Image
# img = cv2.imread("Resources/macaw.png")
#
# cv2.imshow("macaw",img)
#
# cv2.waitKey(0)

#Reading Video
frameWidth = 640
frameHeight = 360

cap = cv2.VideoCapture("Resources/Road.mp4")

#for Webcam
# cap = cv2.VideoCapture(0)
# cap.set(3,frameWidth)
# cap.set(4,frameHeight)


while True:
    success,img = cap.read()
    #img = cv2.resize(img,(frameWidth,frameHeight))

    if not success:
        print("End of video or failed to read frame")
        break

    cv2.imshow("Video", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break