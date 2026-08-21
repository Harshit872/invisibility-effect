# Invisibility Effect

A real-time computer vision project that creates an invisibility effect using a webcam. The project combines background replacement, hand gesture detection, and human segmentation to create different invisibility effects.

## Features

* Real-time webcam processing
* Automatic background capture
* Hand tracking using MediaPipe
* Pinch gesture for Portal Invisibility
* Left-hand open gesture for Full-Body Invisibility
* Real-time image processing using OpenCV
* Gesture-based mode switching

## Technologies Used

* Python 3.12
* OpenCV
* MediaPipe
* NumPy

## How It Works

1. The program captures the background for the first 60 frames.
2. MediaPipe detects hand landmarks and gestures.
3. A pinch gesture activates Portal Invisibility.
4. An open left hand toggles Full-Body Invisibility.
5. OpenCV replaces the detected regions with the captured background.
 
## Controls

| Input          | Action                        |
| -------------- | ----------------------------- |
| Pinch gesture  | Portal Invisibility           |
| Left-hand open | Toggle Full-Body Invisibility |
| `R`            | Reset Portal mode             |
| `Q`            | Quit                          |

## Project Structure

```text
invisibility-effect/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── assets/
    └── screenshots / demo
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Harshit872/invisibility-effect.git
cd invisibility-effect
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python main.py
```

> Note: Stay outside the camera frame during the initial background capture.

## Demo

![Invisibility Effect](assets/demo1.png)

![Invisibility Effect](assets/demo2.png)

![Invisibility Effect](assets/demo3.png)
## Sunday Fun Project

This project is part of the Sunday Fun project series, focused on learning by building practical computer vision and software projects.
