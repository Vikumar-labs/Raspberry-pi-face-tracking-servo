# Raspberry-pi-face-tracking-servo
Real-time face tracking and servo control system using Raspberry Pi 4, OpenCV, CVZone, PCA9685 Driver and MG90S servo motor.
# Real-Time Face Tracking Servo System using Raspberry Pi

A real-time computer vision-based face tracking system that detects a human face from a live camera feed and controls a servo motor to follow the detected face.

The system uses a **Raspberry Pi 4** for image processing and control, a **USB camera** for real-time video acquisition, an **MG90S servo motor** for physical movement, and a **PCA9685 servo driver** for PWM-based servo control.

Face detection is performed using **OpenCV and CVZone**, while the Raspberry Pi communicates with the PCA9685 servo driver through **I2C**.

---

## Project Overview

The objective of this project is to develop a closed-loop face tracking system in which the position of a detected human face is used as feedback for controlling a servo motor.

The USB camera continuously captures video frames. The Raspberry Pi processes these frames and detects the human face.

The center position of the detected face is extracted and used by the control logic to determine the required direction of servo movement.

The servo position is continuously adjusted according to the movement of the detected face.

If a face is not detected, the servo returns to its neutral position of **90 degrees**.



## Demo

![Face Detection Output](images/face-detection-output.jpg)

A complete hardware demonstration video is available here:

`demo/face-tracking-demo.mp4`


## Objectives

- Detect a human face using computer vision.
- Determine the position of the detected face from the camera feed.
- Control a servo motor according to the position of the detected face.
- Implement a feedback mechanism for continuous tracking.
- Return the servo motor to its neutral position when no face is detected.
- Achieve smooth and real-time face tracking.

---

## System Architecture

The basic control flow of the system is:

```text
            Human Face
                ↓
           USB Camera
                ↓
         Raspberry Pi 4
                ↓
          Face Detection
                ↓
      Face Center Position
                ↓
          Control Logic
                ↓
             I2C
                ↓
      PCA9685 Servo Driver
                ↓
          PWM Signal
                ↓
        MG90S Servo Motor
                ↓
      Camera/Servo Movement
                │
                └──── Feedback ────→ Camera
