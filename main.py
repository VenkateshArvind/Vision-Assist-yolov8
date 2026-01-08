import cv2
import threading
import time
import os
from ultralytics import YOLO
from gtts import gTTS
from playsound import playsound

# 1. Initialize YOLOv8 (Downloads automatically on first run)
model = YOLO('yolov8n.pt') 

# 2. Distance Estimation Logic
# We estimate distance based on how wide an object appears in the camera.
# 'Near' if the object takes up more than 40% of the frame width.
FRAME_WIDTH = 640

def speak(text):
    """Background thread to play audio without freezing the video."""
    try:
        filename = "alert.mp3"
        tts = gTTS(text=text, lang='en')
        tts.save(filename)
        playsound(filename)
        os.remove(filename)
    except Exception as e:
        print(f"Audio error: {e}")

# 3. Start Webcam
cap = cv2.VideoCapture(0)
last_alert_time = 0

print("Assistant Started. Press 'q' to quit.")

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    # Run detection
    results = model(frame, conf=0.5, verbose=False)
    
    for r in results:
        for box in r.boxes:
            # Get object details
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            
            # Calculate object width in pixels
            x1, y1, x2, y2 = box.xyxy[0]
            obj_width = x2 - x1
            
            # Distance logic
            distance_tag = "very close" if obj_width > (FRAME_WIDTH * 0.4) else "at a distance"
            
            # Visual feedback on screen
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} ({distance_tag})", (int(x1), int(y1)-10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # Voice alert every 4 seconds
            if time.time() - last_alert_time > 4:
                message = f"{label} is {distance_tag}"
                threading.Thread(target=speak, args=(message,)).start()
                last_alert_time = time.time()

    cv2.imshow("Vision Assistant", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()