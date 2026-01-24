🌟 AI-Powered Hand Gesture Brightness Control

Control your laptop’s screen brightness using hand gestures — powered by MediaPipe, OpenCV, and Python.
Move your fingers to adjust brightness in real time — no buttons, no clicks, just motion.

🧠 Overview

This project uses Google MediaPipe and OpenCV to create an AI-based brightness control system that tracks your hand gestures through your webcam.
The brightness level is determined dynamically by measuring the distance between your thumb and index finger.

When the fingers move closer, the screen dims; when they move apart, the brightness increases — a futuristic, touch-free control mechanism.

🚀 Features
Feature	Description
🎥 Real-time Hand Tracking	Detects hand landmarks using MediaPipe in real time
🖐️ Gesture-Based Brightness Control	Adjust brightness by moving your fingers
⚡ Smooth Interpolation	Brightness changes smoothly and naturally
💡 System-Level Brightness Control	Uses screen-brightness-control to adjust your actual laptop screen brightness
🧩 Lightweight and Fast	Runs easily on standard laptops without GPU requirements
🧰 Tech Stack
Component	Purpose
🐍 Python	Core programming language
🤖 MediaPipe	Real-time hand and landmark detection
🎞️ OpenCV	Webcam feed handling and visual rendering
🔢 NumPy	Mathematical operations and distance calculations
💡 screen-brightness-control	Adjusts the laptop’s brightness programmatically
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

2️⃣ Install Dependencies

Make sure you have Python 3.8+ installed.
Then run:

pip install mediapipe opencv-python numpy screen-brightness-control

▶️ How to Run

Run the main Python script:

python brightness_control.py


Once the webcam window appears:

🖐️ Show your hand to the camera
👉 Adjust the distance between your thumb and index finger to change brightness

✋ Close fingers = Decrease brightness

🖖 Open fingers = Increase brightness

🔴 Press Q to quit the program

🧠 How It Works

The webcam captures a real-time video feed.

MediaPipe detects your hand landmarks (specifically the thumb tip and index finger tip).

The program calculates the Euclidean distance between these two points.

Using linear interpolation (numpy.interp), the distance is mapped to a brightness range (0–100%).

The screen-brightness-control library sets the brightness level accordingly.

A live OpenCV window displays your hand, connection lines, and current brightness percentage.  
will update this repo soon 
stay tuned
