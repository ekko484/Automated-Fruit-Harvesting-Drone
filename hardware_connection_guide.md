# 🚁 Fruit Harvesting Drone — Complete Hardware Connection Guide

> [!NOTE]
> This guide is written for beginners. Every component is explained individually before showing how to connect it. Follow each section in order.

---

## 📐 System Architecture Overview

Your drone has **4 subsystems** that work together:

```
┌─────────────────────────────────────────────────────────────┐
│                      LIPO BATTERY (4S)                       │
└──────────────────┬──────────────────┬───────────────────────┘
                   │                  │
          [Power Distribution]    [UBEC 5V/3A]──[SmartFlex Buck 5V/5A]
                   │                  │                    │
       ┌───────────┴──────┐      [Pixhawk]           [Raspberry Pi 5]
       │  4x ESC + Motor  │      [Flight]                  │
       │  (Flight Power)  │      [Controller]    ┌──────────┼──────────┐
       └──────────────────┘           │           │          │          │
                                  [RC Rx]     [Camera]  [PCA9685]  [MOSFET]
                                  [FlySky]               │          │
                                                 [4x Servos]    [Pump]
```

---

## 🔋 SECTION 1: Power System

### What You Need to Understand First
- Your **LiPo battery** is the main power source for everything.
- **Never connect a LiPo battery wrong** — it can catch fire. Always double check polarity (red = positive, black = negative).
- The **F450 frame has a built-in PCB/PDB** (Power Distribution Board) on the bottom plate. This splits the battery power to all 4 ESCs.

### 1.1 — LiPo Battery → XT60 → Frame PDB

```
LiPo Battery (+) Red wire  ──── XT60 Male Plug (Red)
LiPo Battery (-) Black wire ─── XT60 Male Plug (Black)
                                       │
                                 [Plug into PDB]
                            (F450 bottom PCB plate)
```

- The F450 frame bottom plate has **XT60 solder pads** — solder your XT60 female connector here.
- The red wire goes to the **+** pad, black goes to the **-** pad.

> [!CAUTION]
> ALWAYS connect/disconnect the battery LAST. Never solder anything with the battery connected.

---

## ⚙️ SECTION 2: Motors & ESCs (Electronic Speed Controllers)

### What is a BLDC Motor?
Your **A2212 1000KV brushless motors** spin the propellers. They have 3 wires coming out (no polarity, just 3 phase wires — usually labeled A, B, C or just 3 bare wires).

### What is an ESC?
The **SimonK 30A ESC** converts the DC battery power into 3-phase AC for the motor. It has:
- **Input side (thick wires):** Red (+) and Black (-) → connects to PDB
- **Output side (3 wires):** Connect to motor's 3 wires
- **Signal wire (thin 3-pin servo plug):** Connects to Pixhawk

### 2.1 — PDB → ESC (Power)

For each of the 4 ESCs:
```
ESC Red wire (thick)   ──── PDB + pad (solder)
ESC Black wire (thick) ──── PDB - pad (solder)
```
The F450 frame PCB has 4 sets of solder pads — one for each ESC.

### 2.2 — ESC → Motor

```
ESC Output Wire 1 ──── Motor Wire 1
ESC Output Wire 2 ──── Motor Wire 2
ESC Output Wire 3 ──── Motor Wire 3
```

> [!TIP]
> It doesn't matter which order you connect the 3 motor wires initially. If the motor spins the WRONG direction after powering on, simply **swap any two of the three wires** to reverse direction.

### 2.3 — Motor Placement & Propeller Direction

F450 is a quadcopter. The motors must spin in specific directions:

```
      FRONT
  M1 (CCW) ←   → M2 (CW)
      ║             ║
  M3 (CW)  →   ← M4 (CCW)
      BACK
```

- **CCW (Counter-Clockwise) motors:** Use CCW propellers (marked with CCW or a small dot)
- **CW (Clockwise) motors:** Use CW propellers
- Your 10×4.5 props come in pairs — one CW and one CCW

### 2.4 — ESC Signal Wire → Pixhawk

Each ESC has a thin **3-pin servo connector** (white = signal, red = 5V, black = GND):

```
ESC 1 Signal plug ──── Pixhawk MAIN OUT Port 1
ESC 2 Signal plug ──── Pixhawk MAIN OUT Port 2
ESC 3 Signal plug ──── Pixhawk MAIN OUT Port 3
ESC 4 Signal plug ──── Pixhawk MAIN OUT Port 4
```

> [!IMPORTANT]
> On the Pixhawk MAIN OUT ports, the **signal pin is closest to the outside edge** of the board. Orient the 3-pin connector correctly: White/Yellow=signal (outside), Red=5V (middle), Black=GND (inside).

---

## 🧠 SECTION 3: Pixhawk Flight Controller

### What is Pixhawk?
The **Pixhawk 2.4.8** is the autonomous brain of the drone. It reads sensor data (GPS, accelerometer, gyroscope), processes your RC stick inputs, and tells the ESCs how fast to spin each motor to keep the drone stable. It runs the PX4 firmware.

### Pixhawk Ports Overview

| Port Label | What Connects Here |
|---|---|
| MAIN OUT 1–4 | ESC signal wires (motors) |
| MAIN OUT 5–6 | Optional: Extra servos |
| RC IN | FlySky receiver signal |
| TELEM1 | Telemetry radio (optional) |
| GPS | GPS module (if using) |
| POWER | Power module input |
| USB | Computer for configuration |
| I2C | Compass/external sensors |

### 3.1 — UBEC/Power → Pixhawk POWER Port

The Pixhawk needs **5V regulated power** with current sensing. Connect it via the included **power module** or your UBEC:

```
LiPo Battery (+) ──── UBEC Input (+)
LiPo Battery (-) ──── UBEC Input (-)
UBEC Output (+)  ──── Pixhawk POWER port (Red, pin 1)
UBEC Output (-)  ──── Pixhawk POWER port (Black, pin 6)
```

> [!NOTE]
> The UBEC (5V-6V 3A switch-mode) you bought steps down the LiPo voltage to safe 5V for the Pixhawk. Use the 6-pin DF13 power connector that comes with Pixhawk.

### 3.2 — Anti-Vibration Mount → Pixhawk

The **anti-vibration shock absorber** MUST be placed between the Pixhawk and the drone frame:
1. Stick the anti-vibration plate to the frame using double-sided tape
2. Press the rubber balls into the holes on both plates
3. Mount Pixhawk on top of the anti-vibration plate
4. This protects the IMU (gyroscope) from motor vibrations

---

## 📡 SECTION 4: RC Receiver (FlySky FS-R6B)

### What is it?
The **FlySky FS-R6B** is the 6-channel receiver that pairs with your **FS-CT6B transmitter** (the remote controller). It receives your stick inputs and sends them to the Pixhawk.

### 4.1 — Receiver → Pixhawk

The FS-R6B has multiple output channels. Connect Channel 1–6 as follows:

```
Receiver CH1 (Aileron)  ──── (auto-handled by Pixhawk RC IN via PPM/sBUS)
```

**Easiest Method — Use PPM Encoder or sBUS:**

The FS-R6B supports PPM output. Connect a single 3-pin servo cable:
```
Receiver PPM pin (signal) ──── Pixhawk RC IN (signal, white/yellow wire)
Receiver 5V pin          ──── Pixhawk RC IN (5V, red wire)
Receiver GND pin         ──── Pixhawk RC IN (GND, black wire)
```

> [!NOTE]
> The RC IN port on Pixhawk is a single 3-pin port. Use the PPM output from the receiver — this sends all 6 channels over one wire.

---

## 🍓 SECTION 5: Raspberry Pi 5 (AI Brain)

### What is it?
The **Raspberry Pi 5 (8GB)** runs your YOLOv8 fruit detection and disease classification models. It communicates with Pixhawk and controls all the harvesting/spraying hardware.

### 5.1 — Power → Raspberry Pi 5

```
SmartFlex Buck Module 5V/5A Output (+) ──── RPi 5 USB-C Power (via USB-C cable)
SmartFlex Buck Module 5V/5A Output (-) ──── GND
SmartFlex Buck Module Input (+)         ──── LiPo Battery (+) via PDB
SmartFlex Buck Module Input (-)         ──── LiPo Battery (-) via PDB
```

> [!IMPORTANT]
> Raspberry Pi 5 **requires 5V at 5A** (25W). The SmartFlex TPS56520 module is specifically for this. Do NOT use low-current sources — the Pi will throttle/crash.

### 5.2 — Raspberry Pi GPIO Pinout Reference

```
RPi 5 GPIO Header (40 pins):

Pin 1:  3.3V        Pin 2:  5V
Pin 3:  GPIO2 (SDA) Pin 4:  5V
Pin 5:  GPIO3 (SCL) Pin 6:  GND
Pin 7:  GPIO4       Pin 8:  GPIO14 (TX)
Pin 9:  GND         Pin 10: GPIO15 (RX)
Pin 11: GPIO17      Pin 12: GPIO18
Pin 13: GPIO27      Pin 14: GND
Pin 15: GPIO22      Pin 16: GPIO23
Pin 17: 3.3V        Pin 18: GPIO24
Pin 19: GPIO10(MOSI)Pin 20: GND
Pin 21: GPIO9(MISO) Pin 22: GPIO25
Pin 23: GPIO11(SCLK)Pin 24: GPIO8 (CE0)
Pin 25: GND         Pin 26: GPIO7 (CE1)
Pin 27: ID_SD       Pin 28: ID_SC
Pin 29: GPIO5       Pin 30: GND
Pin 31: GPIO6       Pin 32: GPIO12
Pin 33: GPIO13      Pin 34: GND
Pin 35: GPIO19      Pin 36: GPIO16
Pin 37: GPIO26      Pin 38: GPIO20
Pin 39: GND         Pin 40: GPIO21
```

---

## 📷 SECTION 6: Raspberry Pi Camera Module 3

### What is it?
The **Camera Module 3** connects directly to the Raspberry Pi 5's CSI (Camera Serial Interface) port using the **FPC cable (ribbon cable)** you bought.

### 6.1 — Camera → Raspberry Pi 5

```
Camera Module 3 FPC connector ──── RPi 5 display FPC Cable 300mm ──── RPi 5 CAM port
```

**Step-by-step:**
1. Locate the **CAM/DISP port** on the RPi 5 (there are 2 — use CAM0 or CAM1)
2. Lift the **plastic locking tab** upward gently (don't break it)
3. Slide the **FPC ribbon cable** in with the **silver contacts facing DOWN (toward the board)**
4. Press the locking tab DOWN to secure
5. Connect the other end to the Camera Module 3 the same way

> [!CAUTION]
> Always connect/disconnect the FPC cable with the Pi powered OFF. The connector is fragile. Insert and remove straight — never at an angle.

### 6.2 — Camera Mount

Attach the **Acrylic Adjustable Camera Mount** to the front of the F450 frame, pointing downward or forward for fruit/leaf detection. Use M3 screws + nylon standoffs.

---

## 🔧 SECTION 7: PCA9685 — 16-Channel PWM/Servo Driver

### What is it?
The **PCA9685** is an I2C board that controls up to 16 servos/motors using just 2 wires from the Raspberry Pi. This is how you control your 4× MG995 servos (for the gripper and pruner) without needing 4 separate PWM GPIO pins.

### 7.1 — PCA9685 → Raspberry Pi (I2C)

```
PCA9685 VCC  ──── RPi Pin 1  (3.3V) or Pin 2 (5V) [use 5V for board power]
PCA9685 GND  ──── RPi Pin 6  (GND)
PCA9685 SDA  ──── RPi Pin 3  (GPIO2 / SDA)
PCA9685 SCL  ──── RPi Pin 5  (GPIO3 / SCL)
```

### 7.2 — PCA9685 → Servo Power (External)

> [!IMPORTANT]
> The PCA9685 board has a separate **V+ power terminal** for powering the servos. Do NOT power servos from RPi 5V — MG995 servos draw too much current. Use the UBEC 5V/3A output here.

```
UBEC 5V Output (+) ──── PCA9685 V+ terminal (power rail for servos)
UBEC 5V Output (-) ──── PCA9685 GND terminal
```

### 7.3 — MG995 Servos → PCA9685

Each MG995 servo has a **3-pin connector** (Brown=GND, Red=5V, Orange=Signal):

```
Servo 1 (gripper open/close) ──── PCA9685 Channel 0
Servo 2 (gripper rotation)   ──── PCA9685 Channel 1
Servo 3 (pruner/cutter)      ──── PCA9685 Channel 2
Servo 4 (arm joint/elbow)    ──── PCA9685 Channel 3
```

On the PCA9685 channels:
```
Brown wire (GND)    ──── GND pin (closest to edge marked G)
Red wire (5V)       ──── V+ pin (middle, marked V)
Orange wire (Signal)──── Signal pin (marked S or PWM)
```

---

## 💧 SECTION 8: Pesticide Spraying System

### What is it?
The spray system consists of:
- **Peristaltic Pump (Kamoer NKP-DC-S08B)** — pumps pesticide from container through tube to nozzle
- **Silicone Tube** — connects pump to nozzle
- **IRF520 MOSFET Driver** — lets the Raspberry Pi switch the 12V pump on/off
- **SSR 5V Relay Module** — optional secondary switching layer

### 8.1 — Understanding the MOSFET (IRF520)

The **IRF520 MOSFET** works like an electronically controlled switch. The RPi GPIO pin sends a small signal to open/close the MOSFET, which then switches the higher-power pump on/off.

```
IRF520 Module Pins:
- VCC  = 5V power for module logic
- GND  = Ground
- SIG  = GPIO signal from RPi (controls switching)
- V+   = Battery voltage input for the load (12V for pump)
- V-   = Ground for load
- OUT+ = Positive output to pump
- OUT- = Negative output to pump (GND)
```

### 8.2 — IRF520 → Raspberry Pi

```
IRF520 VCC  ──── RPi Pin 2 (5V)
IRF520 GND  ──── RPi Pin 6 (GND)
IRF520 SIG  ──── RPi Pin 11 (GPIO17) [can use any free GPIO]
```

### 8.3 — IRF520 → Pump Power

```
LiPo Battery (+) via XT60 ──── IRF520 V+  (12V input)
LiPo Battery (-)           ──── IRF520 V-  (GND)
IRF520 OUT+                ──── Pump Red wire (+12V)
IRF520 OUT-                ──── Pump Black wire (GND)
```

### 8.4 — Pump → Silicone Tube → Nozzle

```
250ml Container (pesticide)
       │
  [Inlet tube] ──── Pump Inlet Port
                        │
                   Pump Outlet Port ──── [Silicone Tube] ──── Nozzle (spray head)
```

Mount the pump on the drone frame. Keep tube length short to minimize weight.

> [!TIP]
> Use **zip ties** to secure the silicone tube along the drone arm to prevent it from getting caught in propellers.

---

## 🔌 SECTION 9: SSR Module (5V Relay)

### What is it?
The **5V 1-Channel SSR (Solid State Relay)** can be used as an additional switch. In your project, it can control the pump OR used to switch power to the gripper system independently.

```
SSR Module Pins:
- VCC  ──── RPi Pin 4 (5V)
- GND  ──── RPi Pin 9 (GND)
- IN   ──── RPi GPIO pin (e.g., Pin 15 = GPIO22)
- COM  ──── Load power input
- NO   ──── Load output (Normally Open — only connects when signal is HIGH)
```

---

## 🔗 SECTION 10: Pixhawk ↔ Raspberry Pi Communication

### Why Connect Them?
The RPi detects fruit and disease with AI, then needs to tell Pixhawk to **hold position** while harvesting, and send **arm/disarm** commands.

### 10.1 — UART Serial Connection (TX/RX)

```
Pixhawk TELEM2 port:
  Pin 1: 5V
  Pin 2: TX (Pixhawk transmits here)
  Pin 3: RX (Pixhawk receives here)
  Pin 4: CTS
  Pin 5: RTS
  Pin 6: GND

RPi 5 UART:
  Pin 8:  GPIO14 (TX)
  Pin 10: GPIO15 (RX)
  Pin 6:  GND
```

**Cross-connect TX and RX:**
```
Pixhawk TELEM2 TX (Pin 2) ──── RPi GPIO15 (RX, Pin 10)
Pixhawk TELEM2 RX (Pin 3) ──── RPi GPIO14 (TX, Pin 8)
Pixhawk TELEM2 GND (Pin 6)──── RPi GND (Pin 6)
```

> [!WARNING]
> Pixhawk TELEM serial is **3.3V level** — safe to connect directly to RPi 5 GPIO (also 3.3V). Do NOT connect 5V serial lines to RPi GPIO — it will damage the Pi.

---

## 🛬 SECTION 11: Landing Gear

### Connection
The **ABS 4-leg landing gear** simply clips/screws onto the bottom of the F450 frame bottom plate using the included screws or M3 bolts. No electrical connections needed.

1. Align the landing gear mount holes with the F450 bottom arm holes.
2. Insert M3×9MM nylon standoffs into the landing gear legs (for vibration dampening).
3. Screw M3 screws to secure.

---

## ⚡ SECTION 12: Complete Power Distribution Summary

```
LiPo Battery (4S, 4000–5200mAh)
│
├── XT60 → F450 PDB (bottom PCB plate)
│         ├── ESC 1 (Motor 1)
│         ├── ESC 2 (Motor 2)
│         ├── ESC 3 (Motor 3)
│         └── ESC 4 (Motor 4)
│
├── Buck Converter → IRF520 V+ (12V for pump)
│
├── UBEC 5V/3A Output:
│        ├── Pixhawk POWER port
│        └── PCA9685 V+ (servo power rail)
│
└── SmartFlex Buck 5V/5A Output:
         └── Raspberry Pi 5 (USB-C, 5A)
```

---

## 📋 SECTION 13: GPIO Pin Assignment Summary (Raspberry Pi 5)

| GPIO | Pin | Connected To |
|---|---|---|
| GPIO2 (SDA) | Pin 3 | PCA9685 SDA |
| GPIO3 (SCL) | Pin 5 | PCA9685 SCL |
| GPIO14 (TX) | Pin 8 | Pixhawk TELEM2 RX |
| GPIO15 (RX) | Pin 10 | Pixhawk TELEM2 TX |
| GPIO17 | Pin 11 | IRF520 SIG (Pump control) |
| GPIO22 | Pin 15 | SSR IN (optional relay) |
| 5V | Pin 2 | IRF520 VCC |
| 5V | Pin 4 | SSR VCC |
| 3.3V | Pin 1 | PCA9685 VCC |
| GND | Pin 6 | IRF520 GND, SSR GND, PCA9685 GND |
| CAM0 port | — | Pi Camera Module 3 (FPC ribbon cable) |

---

## ⚠️ SECTION 14: Safety Rules Before Powering On

> [!CAUTION]
> **PROPELLER SAFETY:** Always remove propellers when testing electronics on the ground. Only attach propellers for actual flight.

> [!CAUTION]
> **BATTERY POLARITY:** Check red=+ and black=- every time before connecting. Reverse polarity will permanently destroy all components instantly.

> [!CAUTION]
> **LIPO FIRE RISK:** Never leave a LiPo charging unattended. Store in a LiPo-safe bag. Never charge a puffy/swollen LiPo.

> [!IMPORTANT]
> **Power-on Order:** 1) Connect battery → 2) Boot RPi → 3) Power Pixhawk → 4) Enable RC transmitter. Reverse this order for shut down.

> [!TIP]
> Use a **multimeter** to check voltage and polarity at each step before connecting sensitive components like the Raspberry Pi.

---

## 🧪 SECTION 15: First-Time Verification Checklist

Before first flight, verify each system:

- [ ] Motors spin in correct direction (CCW/CW as per diagram)
- [ ] All ESC signal wires correctly seated in Pixhawk MAIN OUT 1–4
- [ ] Camera Module visible in `libcamera-hello` test on RPi
- [ ] PCA9685 detected via `i2cdetect -y 1` (should show address 0x40)
- [ ] Pump activates when GPIO17 is set HIGH in Python
- [ ] Servos respond to PCA9685 PWM commands
- [ ] Pixhawk connects via MAVLink over serial from RPi
- [ ] RC transmitter paired and all channels respond in Mission Planner
- [ ] Battery voltage reads correct in Mission Planner

---

## 🔩 Recommended Tools

| Tool | Why Needed |
|---|---|
| Soldering iron + solder | ESC pads on PDB, XT60 connectors |
| Multimeter | Verify voltage/polarity before connecting |
| Small Phillips screwdriver | Frame assembly |
| Allen key set (M2–M3) | Motor mounting screws |
| Heat shrink tubing | Insulate solder joints |
| Zip ties (10cm & 20cm) | Cable management |
| Double-sided foam tape | Mount Pixhawk anti-vibration plate |

---

## 🗺️ SECTION 16: Actionable Next Steps Walkthrough

### 📍 STEP 1 — Connect Power System (PDB Soldering)

The **F450 frame's bottom plate IS the power distribution board (PDB)**. You must solder the ESC power wires and the main battery XT60 connector here.

#### Wiring Diagram (F450 Bottom Plate)
```mermaid
graph TD
    BATT[LiPo Battery XT60] -->|+ Thick Red Wire| F450_POS((F450 PCB + Pad))
    BATT -->|- Thick Black Wire| F450_NEG((F450 PCB - Pad))
    
    F450_POS -->|+ Red Wire| ESC1[ESC 1 Power]
    F450_NEG -->|- Black Wire| ESC1
    
    F450_POS -->|+ Red Wire| ESC2[ESC 2 Power]
    F450_NEG -->|- Black Wire| ESC2
    
    F450_POS -->|+ Red Wire| ESC3[ESC 3 Power]
    F450_NEG -->|- Black Wire| ESC3
    
    F450_POS -->|+ Red Wire| ESC4[ESC 4 Power]
    F450_NEG -->|- Black Wire| ESC4
```

### 📍 STEP 2 — Mount Pixhawk
1. Place the **anti-vibration rubber mount** in the center of the frame.
2. Mount **Pixhawk** squarely on top of it.
3. Make sure the **ARROW** on the Pixhawk points directly FORWARD (the direction the camera will face).
4. Secure the mount to the frame using M3 nylon screws.

### 📍 STEP 3 — Connect ESCs to Pixhawk
Each ESC has a thin 3-pin signal wire. Plug them into the Pixhawk **MAIN OUT** ports:

*   **ESC 1 (Front-Right)** ──► MAIN OUT 1
*   **ESC 2 (Rear-Left)** ──► MAIN OUT 2
*   **ESC 3 (Front-Left)** ──► MAIN OUT 3
*   **ESC 4 (Rear-Right)** ──► MAIN OUT 4

*(Note: White or Yellow signal wire faces UP/OUT, Black ground wire faces DOWN/IN)*

### 📍 STEP 4 — Connect FlySky Receiver
1. Use a PPM encoder or connect the appropriate signal pin from your FS-R6B receiver to the **RC IN** port on the Pixhawk.
2. The receiver gets its power directly from the Pixhawk RC port.

### 📍 STEP 5 — Install Mission Planner
1. On your laptop, download and install **Mission Planner** from `ardupilot.org/planner`.
2. Connect the Pixhawk to your laptop using a micro-USB cable.

### 📍 STEP 6 — Initial Configuration
In Mission Planner, perform the mandatory hardware setups:
1. **Frame Type:** Select X-configuration (Quad).
2. **Accelerometer Calibration:** Rotate the drone as instructed on screen.
3. **Radio Calibration:** Turn on your FlySky transmitter, move all sticks to their extremes so Pixhawk learns the limits.
4. **ESC Calibration:** Essential to make all 4 motors spin at the exact same time when pushing throttle.
5. **Motor Test:** In the optional hardware tab, perform a motor test to verify each motor spins the right way (A goes to front-right, B to rear-right, C to rear-left, D to front-left. Spin directions must match standard quad-X setup).

### 📍 STEP 7 — Attach Propellers (LAST)
> [!CAUTION]
> Only do this step when you are ready to take it outside for hover. Ground testing must be done without props!

*   **CW props:** Front-Left, Rear-Right
*   **CCW props:** Front-Right, Rear-Left

### 📍 STEP 8 — First Hover (Manual Control)
1. Go outside to an open, safe area.
2. Ensure transmitter is in **Stabilize mode** on the flight mode switch.
3. Arm the drone (usually Throttle Down + Yaw Right).
4. Slowly increase the throttle until the drone becomes light on its landing gear. Adjust trim if needed, then pop into a low hover.
