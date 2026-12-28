# 🖐️ Finger Gesture Controlled Scrolling

A touchless scrolling application built using Python and MediaPipe Hand Landmarker that allows users to control computer screen scrolling using simple index finger movements.

## 📌 About the Project

This project uses computer vision and real-time hand tracking to control screen scrolling without using a mouse or keyboard.

The webcam detects hand landmarks, tracks the index fingertip, and translates its vertical movement into scrolling commands.

## ✨ Features

- Real-time hand tracking.
- Index finger movement detection.
- Touchless screen scrolling.
- Webcam-based interaction.
- Smooth scrolling control.

## 🛠️ Technologies Used

- Python
- MediaPipe Hand Landmarker
- OpenCV
- Computer Vision

## 📂 Project Structure

```text
Finger-Gesture-Controlled-Scrolling/
│
├── main.py
├── hand_landmarker.task
├── requirements.txt
└── README.md
```

## ⚙️ How It Works

1. The webcam captures live video.
2. MediaPipe Hand Landmarker detects hand landmarks.
3. The application tracks the index fingertip.
4. Vertical finger movement is detected.
5. The movement is converted into scrolling commands.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sanvinetha/Finger-Gesture-Controlled-Scrolling
```

### 2. Open the project folder

```bash
cd Finger-Gesture-Controlled-Scrolling
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## 🔮 Future Improvements

- Multiple gesture support.
- Adjustable scrolling speed.
- Improved gesture recognition.
- More touchless computer controls.

## 👨‍💻 Author

Created by: Cheruku Sanvi

Created as a personal Python and Computer Vision project.
