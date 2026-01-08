**VisionAssist AI**



Real-Time Assistive Navigation for the Blind VisionAssist AI is a high-performance, real-time object detection system designed to assist visually impaired individuals in navigating their surroundings independently. By leveraging state-of-the-art Computer Vision and spatial analysis, the system identifies environmental obstacles and provides immediate audio feedback regarding their proximity.



**Key Features**



* Real-Time Object Detection: Uses the YOLOv8 architecture to identify 80+ daily object classes (e.g., persons, vehicles, furniture) with high accuracy and low latency.



* Intelligent Proximity Alerts: Implements a geometric distance estimation module that calculates object proximity based on bounding box width-to-pixel ratios, informing users if an object is "Near" or "at a distance".



* Non-Blocking Audio Pipeline: Utilizes Python Multi-threading to decouple the AI inference engine from the Text-to-Speech (gTTS) output, ensuring a smooth, high-FPS video feed while processing audio alerts.



* Optimized for Edge Devices: Designed with a small model footprint, making it suitable for deployment on standard laptops or standalone systems like Raspberry Pi.



**Tech Stack**

* Language: Python 3.12



* Computer Vision: OpenCV, Ultralytics (YOLOv8)



* Audio Engine: gTTS (Google Text-to-Speech), Pygame



* Concurrency: Python Threading Module



**Prerequisites**



* Python 3.12: Recommended for library stability.



* Webcam: Built-in laptop camera or external USB camera.



**Running the Assistant**



Simply run the main script to start the live camera feed and audio feedback: python main.py



**Project Structure**



* main.py: The core application handling AI inference, distance logic, and threading.
* 
* no\_obj.py: A utility script for generating pre-rendered audio alerts.
* 
* coco.names: Configuration file containing all 80 detectable object classes.
