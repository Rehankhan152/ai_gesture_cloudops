import cv2
import mediapipe as mp
import boto3
import os
from dotenv import load_dotenv

load_dotenv()

INSTANCE_ID = os.getenv("INSTANCE_ID")
REGION = os.getenv("REGION")

ec2 = boto3.client('ec2', region_name=REGION)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

def start_instance(instance_id):
    print(f"Starting instance {instance_id}")
    ec2.start_instances(InstanceIds=[instance_id])

def stop_instance(instance_id):
    print(f"Stopping instance {instance_id}")
    ec2.stop_instances(InstanceIds=[instance_id])

def detect_gesture(landmarks):
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]

    if thumb_tip.y < index_tip.y - 0.1:
        return "THUMBS_UP"
    elif thumb_tip.y > index_tip.y + 0.1:
        return "THUMBS_DOWN"
    return "UNKNOWN"

cap = cv2.VideoCapture(0)
with mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7) as hands:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(image)

        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                gesture = detect_gesture(hand_landmarks.landmark)
                cv2.putText(image, gesture, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                if gesture == "THUMBS_UP":
                    start_instance(INSTANCE_ID)
                elif gesture == "THUMBS_DOWN":
                    stop_instance(INSTANCE_ID)

        cv2.imshow('Gesture Control', image)
        if cv2.waitKey(5) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()