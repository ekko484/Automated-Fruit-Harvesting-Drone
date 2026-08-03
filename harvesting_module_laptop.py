"""
harvesting_module_laptop.py
----------------------------
Fruit Harvesting Detection Module — LAPTOP DEMO VERSION
Uses the laptop webcam (cv2.VideoCapture) instead of PiCamera2.
Hardware triggers are simulated with console output.

Usage: Run via launcher_laptop.py
"""

import cv2
import time
from ultralytics import YOLO
import os

# =============================================================================
# CONFIGURATION
# =============================================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to your trained fruit detection model
MODEL_PATH = os.path.join(SCRIPT_DIR, "weights", "fruit_detection_best.pt")

FRUIT_CLASSES = ["mango", "guava", "apple"]
CONFIDENCE_THRESHOLD = 0.50   # Lowered slightly for laptop demo
HARVEST_COOLDOWN = 3.0        # Seconds between consecutive harvest triggers
CAMERA_SOURCE = 0             # 0 = default laptop webcam


# =============================================================================
# HARDWARE INTERFACE SIMULATION
# =============================================================================
def trigger_harvest(fruit_name: str, confidence: float):
    """Simulates the robotic arm harvest signal (console output only)."""
    print(f"\n[HARVEST] >>> HARVESTING ARM ACTIVATED <<<")
    print(f"[HARVEST] Target Fruit : {fruit_name} ({confidence:.0%} confidence)")
    print(f"[HARVEST] Arm Signal   : PICK")
    time.sleep(0.5)
    print(f"[HARVEST] Arm Signal   : RETRACT")
    print(f"[HARVEST] ---------------------------------\n")


# =============================================================================
# MAIN DETECTION LOOP
# =============================================================================
def run(stop_event):
    """
    Main function called by launcher_laptop.py.
    stop_event: threading.Event — set by GUI when user clicks Stop.
    """
    # Resolve model path
    model_path = MODEL_PATH
    print(f"[Harvesting] Loading model: {model_path}")

    if not os.path.exists(model_path):
        print("[Harvesting] ERROR: No trained model found.")
        print(f"[Harvesting] Looked in: {MODEL_PATH}")
        return

    try:
        model = YOLO(model_path)
    except Exception as e:
        print(f"[Harvesting] ERROR: Could not load model — {e}")
        return

    # ---- Initialize Laptop Webcam ----
    print(f"[Harvesting] Opening laptop camera (source={CAMERA_SOURCE})...")
    cap = cv2.VideoCapture(CAMERA_SOURCE)
    if not cap.isOpened():
        print("[Harvesting] ERROR: Could not open webcam. Check if another app is using it.")
        del model
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("[Harvesting] Webcam started. Showing live detection window.")
    print("[Harvesting] Press 'Q' in the video window OR click 'Stop' to exit.\n")

    last_harvest_time = 0
    window_name = "AgriDrone — Fruit Harvesting"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 600)

    try:
        while not stop_event.is_set():
            ret, frame = cap.read()
            if not ret:
                print("[Harvesting] WARNING: Failed to grab frame from webcam.")
                time.sleep(0.1)
                continue

            # Run YOLO inference
            results = model(frame, verbose=False)

            for result in results:
                if result.boxes is None:
                    continue

                for box in result.boxes:
                    conf = float(box.conf[0])
                    cls_id = int(box.cls[0])
                    fruit_name = model.names.get(cls_id, f"Class_{cls_id}")

                    if conf < CONFIDENCE_THRESHOLD:
                        continue

                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    # Draw detection box
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 50), 3)
                    label = f"{fruit_name}  {conf:.0%}"
                    label_y = y1 - 12 if y1 > 20 else y1 + 20
                    cv2.putText(frame, label, (x1, label_y),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 200, 50), 2)

                    # Trigger harvest if cooldown allows
                    current_time = time.time()
                    if fruit_name.lower() in FRUIT_CLASSES and \
                       (current_time - last_harvest_time) > HARVEST_COOLDOWN:
                        trigger_harvest(fruit_name, conf)
                        last_harvest_time = current_time
                        print(f"[HARVEST TRIGGER] {fruit_name} @ "
                              f"Center=({(x1+x2)//2}, {(y1+y2)//2})")
                        # Flash green border
                        cv2.rectangle(frame, (0, 0),
                                      (frame.shape[1], frame.shape[0]), (0, 255, 0), 10)

            # Mode label overlay
            cv2.putText(frame, "MODE: FRUIT HARVESTING", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
            cv2.putText(frame, "Press Q to stop", (10, frame.shape[0] - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (150, 150, 150), 1)

            cv2.imshow(window_name, frame)

            # Allow 'Q' key to stop (checks every 1ms)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                stop_event.set()
                break

    except Exception as e:
        print(f"[Harvesting] Loop interrupted: {e}")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        del model
        print("[Harvesting] Module stopped. Resources released.")
