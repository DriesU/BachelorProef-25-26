import cv2

def crop_keyboard(frame):
    """
    Crop klavier uit frame.
    Coördinaten moet je eventueel finetunen.
    """
    h, w, _ = frame.shape
    y1, y2 = int(0.4 * h), int(0.9 * h)
    x1, x2 = int(0.05 * w), int(0.95 * w)
    return frame[y1:y2, x1:x2]

def preprocess_frame(frame):
    frame = crop_keyboard(frame)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.resize(gray, (224, 64))  # breed, laag (klavier)
    gray = gray / 255.0
    return gray
