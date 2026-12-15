# 🖥️ OpenCV & Machine Learning Practice

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-blue?logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Learning-orange" />
</p>

### A collection of Python implementations and practical exercises in Image Processing, Computer Vision and Machine Learning.

Welcome to my **OpenCV & Machine Learning Practice Repository!**

This repository contains Python programs and hands-on exercises completed as part of my online Machine Learning course.

Through these implementations, I am exploring fundamental computer vision concepts, image manipulation techniques, face detection, face recognition, facial emotion recognition, motion detection and camera-based applications.

The main objective is to strengthen my Python programming skills and gain practical experience with computer vision technologies.

---

## 📌 Table of Contents

- [Topics Covered](#-topics-covered)
- [Technologies Used](#-technologies-used)
- [Repository Structure](#-repository-structure)
- [Program Overview](#-program-overview)
- [Installation and Setup](#-installation-and-setup)
- [Learning Objectives](#-learning-objectives)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 📚 Topics Covered

| Topic | Description |
|---|---|
| Image Processing | Image reading, displaying and conversion |
| Grayscale Processing | Converting colour images into grayscale |
| Face Detection | Face detection using Haar Cascade |
| Face Recognition | Exploring Fisherface techniques |
| Facial Emotion Recognition | Recognizing facial emotions |
| Motion Detection | Detecting moving objects using video frames |
| Colour Tracking | Detecting and tracking colours using HSV |
| Camera Integration | Capturing images and video from cameras |

---

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and computer vision |
| NumPy | Numerical and array operations |
| imutils | Image resizing and contour utilities |
| Haar Cascade | Face detection |
| FisherFace | Face recognition |
| facial_emotion_recognition | Facial emotion recognition |
| Git | Version control |
| GitHub | Code hosting and project management |

---

## 📂 Repository Structure

```text
openCv-and-ML-Practice/
│
├── FaceDetection.py
├── camera_phn.py
├── colorCalibration.py
├── facial_emotions.py
├── fisherface.py
├── haarcascade.py
├── jpgtogray.py
├── pngtojpg.py
├── read_frame_from_camera.py
│
├── haarcascade_frontalface_default.xml
│
├── flower.jpg
├── graynew.png
│
├── README.md
├── LICENSE
└── .gitignore
```

*Note: The datasets used for certain exercises are not included in this repository.*

---

## 💻 Program Overview

The repository includes the following practical implementations:

### 1. Image Processing

| Program | Description |
|---|---|
| `jpgtogray.py` | Reads a colour image and converts it into grayscale using OpenCV. |
| `pngtojpg.py` | Reads and saves an image using OpenCV. |

### 2. Face Detection

| Program | Description |
|---|---|
| `haarcascade.py` | Detects human faces using the Haar Cascade Classifier. |
| `FaceDetection.py` | Captures face images through a webcam and stores them for dataset creation. |

**Technique:** Haar Cascade Classifier.

**Required file:** `haarcascade_frontalface_default.xml`

### 3. Face Recognition

**Program:** `fisherface.py`

Explores face recognition using the FisherFace algorithm.

Main operations:
- Loads face images from a dataset.
- Assigns labels to individuals.
- Trains a face recognition model.
- Performs face prediction using camera input.

**Algorithm:** FisherFace (based on Linear Discriminant Analysis).

*Note: A separately prepared face dataset is required to train and test this program.*

### 4. Facial Emotion Recognition

**Program:** `facial_emotions.py`

Explores facial emotion recognition using a Python emotion recognition library and camera input.

**Library:** `facial_emotion_recognition`

### 5. Motion Detection

**Program:** `read_frame_from_camera.py`

Detects moving objects using consecutive camera frames.

Main operations:
- Captures video frames.
- Converts frames into grayscale.
- Applies Gaussian Blur.
- Calculates differences between frames.
- Performs thresholding and dilation.
- Detects contours and identifies moving objects.

### 6. Colour Detection and Tracking

**Program:** `colorCalibration.py`

Implements colour detection and tracking using HSV colour space.

Main operations:
- Captures webcam frames.
- Converts BGR images into HSV.
- Creates colour masks using HSV threshold values.
- Applies morphological operations.
- Detects contours.
- Identifies the centre of the detected object.

### 7. Camera Integration

**Program:** `camera_phn.py`

Captures images from a phone camera stream using a URL.

Libraries used:
- urllib
- OpenCV
- NumPy
- imutils

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jaishree-cse/openCv-and-ML-Practice.git
```

### 2. Navigate to the Project Directory

```bash
cd openCv-and-ML-Practice
```

### 3. Install Basic Dependencies

```bash
pip install opencv-contrib-python numpy imutils
```

For facial emotion recognition:

```bash
pip install facial-emotion-recognition
```

### 4. Run a Python Program

For example:

```bash
python jpgtogray.py
```

To run face detection:

```bash
python haarcascade.py
```

To run motion detection:

```bash
python read_frame_from_camera.py
```

**Note:**
- Some programs require a webcam or phone camera stream.
- Image-processing programs require valid image paths.
- Face recognition requires a separately prepared face dataset.
- Some programs may require additional dependencies or configuration.

---

## 🎯 Learning Objectives

- Strengthen Python programming fundamentals.
- Understand basic image processing operations.
- Explore face detection and face recognition techniques.
- Gain hands-on experience with OpenCV.
- Understand grayscale and HSV colour spaces.
- Work with real-time camera and video frames.
- Implement motion detection and colour tracking.
- Explore practical computer vision applications.
- Maintain and document coding exercises using Git and GitHub.

