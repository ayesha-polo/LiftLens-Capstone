import cv2
import mediapipe as mp
import requests

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, image = cap.read()
    if not success: break
    
    image = cv2.flip(image, 1)
    results = pose.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

    if results.pose_landmarks:
        # Draw the Bright Green Skeleton
        mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
            mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=3, circle_radius=3),
            mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=3, circle_radius=3))
        
        # Send fake data to your server to test the Wix bridge
        try:
            requests.post("http://localhost:8000/update", 
                          params={"score": 92, "status": "Good Depth", "risk": "Low"})
        except:
            pass

    cv2.imshow('LiftLens: Sending Live Data', image)
    if cv2.waitKey(5) & 0xFF == 27: break

cap.release()
cv2.destroyAllWindows()
