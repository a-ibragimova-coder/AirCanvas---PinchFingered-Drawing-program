# Finger Paint🎨

Real-time finger tracking drawing application that lets you paint on screen using hand gestures. Pinch your thumb and index finger to draw colorful strokes in the air!

## Features

- 🖐️ Real-time hand tracking using MediaPipe
- ✍️ Pinch thumb and index finger to draw
- 🎨 7 vibrant colors (Red, Green, Blue, Yellow, Purple, Black, Orange)
- ⌨️ Quick color switching with keyboard shortcuts
- 💾 Persistent drawing canvas
- 📱 Mirror mode for intuitive control
- 🖱️ Visual feedback with pinch detection indicator

## Requirements

- Python 3.7 or higher
- Webcam

## Installation💻

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/finger-paint.git
cd finger-paint
```

2. Install dependencies:
```bash
pip install opencv-python mediapipe numpy
```

## Usage👤

Run the finger paint application:
```bash
python day02_starter.py
```

### Controls🎛️

**Drawing:**
- Pinch your thumb and index finger together to start drawing
- Release the pinch to stop drawing

**Colors:**🎨
- `r` = Red
- `g` = Green (default)
- `b` = Blue
- `y` = Yellow
- `p` = Purple
- `w` = Black
- `o` = Orange

**Other Controls:**
- `c` = Clear canvas
- `q` = Quit application

### How it Works💻

The application uses MediaPipe's hand tracking to detect your hand landmarks in real-time. When you pinch your thumb and index finger within the threshold distance (0.08), it starts drawing on the canvas. The drawing follows your index finger movement while you maintain the pinch gesture.

## Configuration

You can adjust the pinch sensitivity by modifying the `pinch_threshold` variable in the code:
- Lower values (e.g., 0.03) = More sensitive (easier to trigger)
- Higher values (e.g., 0.08) = Less sensitive (requires closer pinch)

## Troubleshooting😧

- **No webcam detected**: Make sure your webcam is connected and not being used by another application
- **Poor tracking**: Ensure good lighting and keep your hand clearly visible to the camera
- **Drawing stops**: Make sure to maintain the pinch gesture while moving your finger

## Dependencies

- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)
- NumPy (`numpy`)

## License

This project is open source and available under the MIT License.