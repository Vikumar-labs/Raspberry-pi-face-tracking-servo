from cvzone.FaceDetectionModule import FaceDetector
import cv2
from adafruit_servokit import ServoKit

# Initialize PCA9685 servo driver
kit = ServoKit(channels=16)

# Initialize USB camera
cap = cv2.VideoCapture(0)

# Initialize face detector
detector = FaceDetector()

# Set servo to neutral position
position = 90
kit.servo[0].angle = position

while True:
    success, img = cap.read()

    # Flip the camera image horizontally
    img = cv2.flip(img, 1)

    # Detect faces
    img, bboxs = detector.findFaces(img)

    if bboxs:
        # Get the center of the first detected face
        center1 = bboxs[0]["center"]
        x_medium = center1[0]

        # Determine face position
        a = x_medium // 62

        # Move servo according to face position
        if 5 < a < 20:
            position += 1.5

        elif 1 < a < 4:
            position -= 1.5

        kit.servo[0].angle = position

    else:
        # Return servo to neutral position when no face is detected
        position = 90
        kit.servo[0].angle = position

    # Display camera output
    cv2.imshow("Image", img)

    # Press 'q' to stop the program
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release camera and close OpenCV windows
cap.release()
cv2.destroyAllWindows()
