from flask import Flask, render_template, Response, jsonify, request, redirect, url_for
import cv2
from ultralytics import YOLO
import os
from werkzeug.utils import secure_filename
from flask import send_from_directory

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = "uploads"
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)



# Load YOLO model
YOLO_MODEL_PATH = "runs/detect/pothole_detector/weights/best.pt"
model = YOLO(YOLO_MODEL_PATH)

# Global detection count
detection_count = 0

## ---------------------- Image Detection ----------------------
@app.route('/upload_image', methods=['POST'])
def upload_image():
    if 'image_file' not in request.files:
        return redirect(url_for('index'))

    file = request.files['image_file']
    if file.filename == '':
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    # Read and detect
    img = cv2.imread(file_path)
    results = model(img, conf=0.25)[0]  # Get the first (and only) result

    # Correct detection count
    detection_count = len(results.boxes)

    # Draw all bounding boxes
    annotated_img = results.plot()  # YOLOv8 returns all boxes when you call plot()
    annotated_filename = "annotated_" + filename
    save_path = os.path.join(app.config['UPLOAD_FOLDER'], annotated_filename)
    cv2.imwrite(save_path, annotated_img)

    # Pass only filename to template
    return render_template(
    'index.html',
    image_file=os.path.join('uploads', "annotated_" + filename),
    image_detection=True,
    detection_count=detection_count
)



# ---------------------- Video Detection ----------------------
def generate_frames(file_path):
    global detection_count
    cap = cv2.VideoCapture(file_path)
    while True:
        success, frame = cap.read()
        if not success:
            break
        results = model(frame)
        detection_count = len(results[0].boxes)
        annotated_frame = results[0].plot()
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/upload_video', methods=['POST'])
def upload_video():
    if 'video_file' not in request.files:
        return redirect(url_for('index'))

    file = request.files['video_file']
    if file.filename == '':
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    return render_template('index.html', video_file=filename, video_detection=True)

@app.route('/video_feed')
def video_feed():
    filename = request.args.get('filename')
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    return Response(generate_frames(file_path),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/detection_count')
def get_detection_count():
    return jsonify({'detections': detection_count})

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')
