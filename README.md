# AI-Powered Cloud Operations via Finger Gesture Recognition

This project enables real-time AWS cloud operations (like starting/stopping EC2 instances) using AI-based hand gesture recognition from a webcam feed.

## Components

- **Computer Vision**: Mediapipe + OpenCV for gesture recognition
- **ML Inference**: Simple gesture classification model
- **AWS Integration**: Boto3 for executing EC2 operations
- **Realtime Feed**: Webcam input via OpenCV

## Requirements

- Python 3.8+
- OpenCV
- Mediapipe
- Boto3

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Configure AWS credentials (`~/.aws/credentials`)
3. Run: `python main.py`

## Supported Gestures

- **Thumbs Up** – Start EC2 instance
- **Thumbs Down** – Stop EC2 instance

## Environment Variables

Set your EC2 instance ID in `.env`:

```env
INSTANCE_ID=i-0abcdef1234567890
REGION=us-east-1
```

## Disclaimer

For demonstration only. Not production-grade secure.# ai_gesture_cloudops
