# Pothole-detection-using-yolo
This project implements an automated pothole detection system using a YOLOv8 object-detection model. The system detects potholes in both images and live/recorded video streams and provides a web interface (Flask) that supports image uploads and video playback with pause/resume and frame-by-frame inspection.

Project Description

Manual road inspection is slow, inconsistent and hazardous. Automating pothole detection from dashcam or inspection videos speeds up identification, enables quantitative reporting, and improves response time. This project uses YOLOv8 for accurate, fast detection, and integrates the model with a Flask web app for easy use by non-technical operators.

Dataset

Total images: 664 labeled pothole images.
Annotations: Bounding-box annotations (YOLO format: class x_center y_center width height normalized).
Image sources: Road inspection photos, dashcams, public datasets, and manually collected images.
Splits: Recommended split — 80% train, 10% validation, 10% test (adjust as needed).
Augmentation: Recommended (used during training): random flips, scale, HSV jitter, random crop, brightness/contrast adjustments to increase robustness to lighting and viewpoint variation.



# After traing a yolo model to predict the potholes
<img width="1920" height="1920" alt="image" src="https://github.com/user-attachments/assets/1ff5af77-b722-465b-a3e0-45106b495528" />

# Testing to predicting the potholes


<img width="400" height="400" alt="image" src="https://github.com/user-attachments/assets/80d22f65-8f80-4f02-b61b-fddf62492239" />

# Using Flask :
integrates the model with a Flask web app for easy use by non-technical operators

Home page

<img width="889" height="500" alt="image" src="https://github.com/user-attachments/assets/24c60802-6f01-4c0a-854e-77ccef739ac8" />


Detecting in images


<img width="886" height="498" alt="image" src="https://github.com/user-attachments/assets/e8ff9e1f-f575-4cfc-bebd-15f1bb29d744" />


Detecting in videos


<img width="883" height="497" alt="image" src="https://github.com/user-attachments/assets/4ca6f092-1500-4093-a3c8-d0b8e54df947" />



