# filepath: finger_paint.py
import cv2
import mediapipe as mp
import numpy as np
import sys

# Initialize webcam
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("ERROR: No webcam found.")
    sys.exit(1)

# Initialize MediaPipe Hand Detection
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.5
)

# Canvas for drawing
canvas = None
drawing = False
prev_pos = None
pinch_threshold = 0.08  # Distance threshold for pinch detection
brush_color = (0, 255, 0)  # BGR: Green
brush_thickness = 5

# Color options (BGR format)
colors = {
    'g': (0, 255, 0),      # Green
    'r': (0, 0, 255),      # Red
    'b': (255, 0, 0),      # Blue
    'y': (0, 255, 255),    # Yellow
    'p': (255, 0, 255),    # Purple
    'w': (0, 0, 0),        # Black (on white canvas)
    'o': (0, 165, 255),    # Orange
}
color_names = {
    'g': 'Green',
    'r': 'Red',
    'b': 'Blue',
    'y': 'Yellow',
    'p': 'Purple',
    'w': 'Black',
    'o': 'Orange',
}
current_color_key = 'g'

# Finger landmark indices
THUMB_TIP = 4
INDEX_TIP = 8
INDEX_PIP = 6

print("=== Finger Paint ===")
print("Pinch thumb + index to draw")
print("\nColor options (press during drawing):")
print("  'r' = Red   | 'g' = Green | 'b' = Blue")
print("  'y' = Yellow | 'p' = Purple | 'w' = Black | 'o' = Orange")
print("\nOther controls:")
print("  'c' = Clear canvas")
print("  'q' = Quit\n")

def calculate_distance(point1, point2):
    """Calculate Euclidean distance between two points"""
    return np.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    h, w, c = frame.shape
    
    # Initialize canvas on first frame
    if canvas is None:
        canvas = np.ones((h, w, 3), dtype=np.uint8) * 255
    
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Get thumb and index finger positions
            thumb = hand_landmarks.landmark[THUMB_TIP]
            index_tip = hand_landmarks.landmark[INDEX_TIP]
            index_pip = hand_landmarks.landmark[INDEX_PIP]
            
            thumb_pos = (int(thumb.x * w), int(thumb.y * h))
            index_pos = (int(index_tip.x * w), int(index_tip.y * h))
            
            # Calculate pinch distance
            pinch_distance = calculate_distance(
                (thumb.x, thumb.y),
                (index_tip.x, index_tip.y)
            )
            
            # Draw landmarks
            cv2.circle(frame, thumb_pos, 5, (255, 0, 0), -1)
            cv2.circle(frame, index_pos, 5, (0, 255, 0), -1)
            cv2.line(frame, thumb_pos, index_pos, (200, 200, 200), 2)
            
            # Check if pinching
            is_pinching = pinch_distance < pinch_threshold
            
            if is_pinching:
                cv2.putText(frame, "PINCHING", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                if drawing and prev_pos is not None:
                    cv2.line(canvas, prev_pos, index_pos, brush_color, brush_thickness)
                drawing = True
                prev_pos = index_pos
            else:
                drawing = False
            
            cv2.putText(frame, f"Pinch: {pinch_distance:.3f}", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.putText(frame, "Controls: 'c' clear | 'q' quit", (10, h - 10), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(frame, f"Color: {color_names[current_color_key]} (r/g/b/y/p/w/o)", (10, h - 40), 
               cv2.FONT_HERSHEY_SIMPLEX, 0.5, brush_color, 1)
    
    # Blend canvas with frame
    output = cv2.addWeighted(frame, 0.7, canvas, 0.3, 0)
    cv2.imshow('Finger Paint', output)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        canvas = np.ones((h, w, 3), dtype=np.uint8) * 255
        print("Canvas cleared")
    elif chr(key) in colors:
        current_color_key = chr(key)
        brush_color = colors[current_color_key]
        print(f"Color changed to: {color_names[current_color_key]}")

cap.release()
cv2.destroyAllWindows()
print("Done!")