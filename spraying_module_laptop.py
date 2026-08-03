"""
spraying_module_laptop.py
--------------------------
Pesticide Spraying / Leaf Disease Detection Module — LAPTOP DEMO VERSION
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

# Path to the trained disease classification model
MODEL_PATH = os.path.join(SCRIPT_DIR, "weights", "disease_classification_best.pt")

HEALTHY_CLASSES = {
    "Apple_healthy",
    "guava_healthy",
    "mango_healthy",
    "healthy",
}

CONFIDENCE_THRESHOLD = 0.60   # Lowered slightly for laptop demo
SPRAY_COOLDOWN = 5.0          # Seconds between consecutive spray triggers
MAX_SPRAYS_PER_DISEASE = 4    # Max sprays before requiring a new detection
CAMERA_SOURCE = 0             # 0 = default laptop webcam


# =============================================================================
# HARDWARE INTERFACE SIMULATION
# =============================================================================
def trigger_sprayer(disease_name: str, confidence: float, spray_count: int):
    """Simulates the pesticide pump activation (console output only)."""
    print(f"\n[SPRAYER] >>> PESTICIDE SPRAYER ACTIVATED <<<")
    print(f"[SPRAYER] Disease  : {disease_name} ({confidence:.0%} confidence)")
    print(f"[SPRAYER] Spray #  : {spray_count}/{MAX_SPRAYS_PER_DISEASE}")
    print(f"[SPRAYER] Pump     : OPEN")
    time.sleep(0.8)
    print(f"[SPRAYER] Pump     : CLOSED")
    print(f"[SPRAYER] ---------------------------------\n")


# =============================================================================
# MAIN DETECTION LOOP
# =============================================================================
def run(stop_event):
    """
    Main function called by launcher_laptop.py.
    stop_event: threading.Event — set by GUI when user clicks Stop.
    """
    print(f"[Spraying] Loading model: {MODEL_PATH}")

    if not os.path.exists(MODEL_PATH):
        print("[Spraying] ERROR: No trained disease model found.")
        print(f"[Spraying] Looked in: {MODEL_PATH}")
        print("[Spraying] Please ensure the disease model is trained.")
        return

    try:
        model = YOLO(MODEL_PATH)
    except Exception as e:
        print(f"[Spraying] ERROR: Could not load model — {e}")
        return

    # ---- Initialize Laptop Webcam ----
    print(f"[Spraying] Opening laptop camera (source={CAMERA_SOURCE})...")
    cap = cv2.VideoCapture(CAMERA_SOURCE)
    if not cap.isOpened():
        print("[Spraying] ERROR: Could not open webcam.")
        del model
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("[Spraying] System started. Showing live detection window.")
    print("[Spraying] 5-second safety delay before detection starts...")
    for i in range(5, 0, -1):
        if stop_event.is_set():
            cap.release()
            del model
            return
        print(f"[Spraying] Starting in {i}...")
        time.sleep(1)

    print("[Spraying] Detection active! Press 'Q' in video window or click 'Stop' to exit.\n")

    last_spray_time = 0
    last_disease = None
    spray_count = 0

    window_name = "AgriDrone — Pesticide Spraying"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 800, 600)

    try:
        while not stop_event.is_set():
            ret, frame = cap.read()
            if not ret:
                print("[Spraying] WARNING: Failed to grab frame from webcam.")
                time.sleep(0.1)
                continue

            results = model(frame, verbose=False)

            for result in results:
                # --- Classification model (YOLOv8-cls) ---
                if hasattr(result, 'probs') and result.probs is not None:
                    probs = result.probs
                    cls_id = int(probs.top1)
                    conf = float(probs.top1conf)
                    cls_name = result.names.get(cls_id, f"Class_{cls_id}")
                    is_diseased = cls_name not in HEALTHY_CLASSES

                    color = (0, 0, 255) if is_diseased else (0, 200, 50)
                    status_text = "DISEASED" if is_diseased else "HEALTHY"

                    # Draw status on frame
                    cv2.putText(frame, f"{cls_name}", (10, 70),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
                    cv2.putText(frame, f"Confidence: {conf:.0%}", (10, 105),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                    cv2.putText(frame, status_text, (10, 140),
                                cv2.FONT_HERSHEY_SIMPLEX, 1.0, color, 3)

                    if is_diseased and conf > CONFIDENCE_THRESHOLD:
                        current_time = time.time()
                        # Reset spray count if a new disease is detected
                        if cls_name != last_disease:
                            last_disease = cls_name
                            spray_count = 0

                        should_spray = (
                            (current_time - last_spray_time) > SPRAY_COOLDOWN and
                            spray_count < MAX_SPRAYS_PER_DISEASE
                        )
                        if should_spray:
                            spray_count += 1
                            trigger_sprayer(cls_name, conf, spray_count)
                            last_spray_time = current_time
                            # Flash red border
                            cv2.rectangle(frame, (0, 0),
                                          (frame.shape[1], frame.shape[0]), (0, 0, 255), 10)
                            cv2.putText(frame, "SPRAYING!", (frame.shape[1]//2 - 120, frame.shape[0]//2),
                                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)

                    # Show spray count
                    if last_disease and last_disease == cls_name:
                        cv2.putText(frame, f"Sprays: {spray_count}/{MAX_SPRAYS_PER_DISEASE}",
                                    (10, 175), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

                # --- Detection model (YOLOv8-detect fallback) ---
                elif hasattr(result, 'boxes') and result.boxes is not None:
                    for box in result.boxes:
                        conf = float(box.conf[0])
                        cls_id = int(box.cls[0])
                        cls_name = result.names.get(cls_id, f"Class_{cls_id}")
                        is_diseased = cls_name not in HEALTHY_CLASSES
                        color = (0, 0, 255) if is_diseased else (0, 200, 50)

                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                        cv2.putText(frame, f"{cls_name} {conf:.0%}", (x1, y1 - 10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

                        if is_diseased and conf > CONFIDENCE_THRESHOLD:
                            current_time = time.time()
                            if (current_time - last_spray_time) > SPRAY_COOLDOWN:
                                spray_count += 1
                                trigger_sprayer(cls_name, conf, spray_count)
                                last_spray_time = current_time
                                cv2.rectangle(frame, (0, 0),
                                              (frame.shape[1], frame.shape[0]), (0, 0, 255), 10)

            # Mode label overlay
            cv2.putText(frame, "MODE: PESTICIDE SPRAYING", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 100, 50), 2)
            cv2.putText(frame, "Press Q to stop", (10, frame.shape[0] - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (150, 150, 150), 1)

            cv2.imshow(window_name, frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                stop_event.set()
                break

    except Exception as e:
        print(f"[Spraying] Loop interrupted: {e}")
    finally:
        cap.release()
        cv2.destroyAllWindows()
        del model
        print("[Spraying] Module stopped. Resources released.")
