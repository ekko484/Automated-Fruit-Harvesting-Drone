# Autonomous AgriDrone: AI-Powered Fruit Harvesting & Leaf Disease Spraying 🛸🍎🌿

An automated, intelligent drone-based robotic solution for precision agriculture. This repository contains the source code, pre-trained AI models, and deployment configurations for a drone system capable of **autonomous fruit harvesting** and **real-time leaf disease detection and pesticide spraying**.

Developed as a capstone engineering project in **Computer Science & Engineering (Artificial Intelligence & Machine Learning)**.

---

## 🌟 Key Features

*   **Autonomous Fruit Detection & Harvesting**:
    *   Uses a trained **YOLOv8** object detection model.
    *   Detects and localizes ripe **Mangoes, Guavas, and Apples**.
    *   Automatically schedules robotic picking arm sequences (extend, pick, retract) with a built-in safety cooldown.
*   **Leaf Disease Detection & Targeted Spraying**:
    *   Uses a trained **YOLOv8-cls** classification model to identify leaf diseases.
    *   Includes safety limits (maximum of 4 sprays per diseased leaf with a 5-second interval) to prevent pesticide overuse.
    *   Resets and re-targets automatically when a new disease is detected.
*   **User-Friendly Control Panel**:
    *   A desktop dashboard built with **Tkinter** for launching demo operations.
    *   Runs in a portable **Laptop Demo Mode** using the laptop's built-in webcam.
*   **Hardware-Ready Deployment**:
    *   Designed to deploy on a **Raspberry Pi 5** paired with a **Pixhawk** flight controller.
    *   Uses standard **Pi Camera Module 3**, PCA9685 servo driver, MG995 robotic arm servos, and MOSFET-controlled peristaltic pump for spraying.

---

## 📁 Repository Structure

```text
├── weights/
│   ├── fruit_detection_best.pt          # YOLOv8 weights for fruit detection
│   └── disease_classification_best.pt   # YOLOv8 weights for leaf disease classification
├── launcher_laptop.py                    # Main Tkinter GUI Dashboard
├── harvesting_module_laptop.py           # Fruit detection & harvesting demo script
├── spraying_module_laptop.py             # Disease detection & spraying demo script
├── hardware_connection_guide.md          # Wiring & hardware guide (Raspberry Pi, Servos, Relays)
├── pixhawk_software_setup_guide.md       # Flight controller & Mission Planner setup guide
├── data.yaml                             # Dataset class configurations
├── .gitignore                            # Spec for ignored files (datasets, caches, temp files)
└── README.md                             # Project documentation (this file)
```

---

## 🚀 Getting Started

### 📋 Prerequisites

To run the laptop demo, ensure you have Python 3.8+ installed along with the following libraries:

```bash
pip install ultralytics opencv-python
```

### 💻 Running the Laptop Demo

1. Clone this repository (see Git instructions below).
2. Open your terminal in the repository folder.
3. Run the GUI launcher:
   ```bash
   python launcher_laptop.py
   ```
4. Click **Start Harvesting** or **Start Spraying** to launch the respective module. The program will open your laptop's webcam and run real-time inference using the pre-trained weights in the `weights/` folder.
5. Press **Q** in the video feed window or click **Stop Operation** in the GUI to exit.

---

## 🛠️ Hardware & Flight Configuration

For deploying the software onto the actual drone hardware, refer to the guides included in this repository:
*   **Wiring & GPIO Setup**: [hardware_connection_guide.md](hardware_connection_guide.md)
*   **Pixhawk & Mission Planner Setup**: [pixhawk_software_setup_guide.md](pixhawk_software_setup_guide.md)

---

## 📊 Datasets & AI Model Training

The models were trained using custom annotations in YOLOv8 format:
*   **Apple Dataset**: Sourced from Roboflow Universe - [Drone Harvesting Apple Dataset](https://universe.roboflow.com/droneharvesting/apple-desti-prk8w).
*   **Mango & Guava Datasets**: Aggregated from public domain agricultural datasets and annotated manually.

*Note: Large image datasets are excluded from this Git repository to keep the repository size optimized. You can download or retrain the models using the links above.*

---

## 🎓 About the Developer

*   **Degree**: Bachelor of Technology (B.Tech) in Computer Science & Engineering (Artificial Intelligence & Machine Learning)
*   **Specialization**: Computer Vision, Autonomous Systems, and Applied AI/ML
