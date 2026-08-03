# Pixhawk Software Setup Guide
### Fruit Harvesting Drone — Step-by-Step

> **Hardware Status (from your build):**
> - ✅ Pixhawk fixed on top plate
> - ✅ Raspberry Pi placed on top plate (needs fixing)
> - ✅ ESC beep test passed — motors and ESCs are functional
> - ⏳ SD card is inserted in Pixhawk (good — logs and parameters will be stored there)

---

## STEP 1: Install Ground Control Station (GCS) Software on Your Laptop

You need **Mission Planner** (Windows) to configure the Pixhawk.

1. Go to: [https://ardupilot.org/planner/docs/mission-planner-installation.html](https://ardupilot.org/planner/docs/mission-planner-installation.html)
2. Download and install **Mission Planner** (`.msi` installer)
3. Also install the required driver: **Silicon Labs CP210x USB-to-UART** driver (comes bundled with Mission Planner)
4. Restart your laptop after installation

> **Alternative:** You can also use **QGroundControl** from [qgroundcontrol.com](https://qgroundcontrol.com) — both work with Pixhawk.

---

## STEP 2: Connect Pixhawk to Your Laptop via USB

1. Use a **Micro-USB cable** (not a charging-only cable — must be data cable)
2. Plug the Micro-USB end into the **Pixhawk's USB port** (the port on the side of the Pixhawk)
3. Plug the other end into your **laptop**
4. The Pixhawk will power on from USB — LEDs will flash
5. Windows will recognize it and install drivers automatically

> **Do NOT connect the battery at this stage.** USB power is sufficient for configuration.

---

## STEP 3: Flash ArduPilot Firmware onto the Pixhawk

1. Open **Mission Planner**
2. **Do NOT click Connect yet** — leave the COM port disconnected for now
3. Go to: `Setup → Install Firmware`
4. Mission Planner will show firmware options. Select:
   - **Copter** → Choose `ArduCopter` (for a quadcopter/hexacopter)
   - Select the latest **stable** version (e.g., ArduCopter 4.x.x)
5. Click the **Quad** icon (4 rotors) if your drone is a quadcopter, or **Hexa** if 6 rotors
6. Mission Planner will ask: *"Are you sure?"* → Click **Yes**
7. Wait for the firmware to flash — **do not disconnect** during this process (~2 minutes)
8. Once done, Mission Planner will say *"Upload Complete"*
9. The Pixhawk will automatically reboot

---

## STEP 4: Connect Mission Planner to the Pixhawk

1. In Mission Planner (top right), select the correct **COM port** from the dropdown
   - It will appear as something like `COM3`, `COM4`, etc.
2. Set the **baud rate** to `115200`
3. Click **CONNECT** (green button, top right)
4. Mission Planner will download parameters from the Pixhawk — wait for it to finish
5. You should now see the **HUD (artificial horizon)** moving on screen ✅

---

## STEP 5: Mandatory Hardware Setup

### 5A — Frame Type Selection
1. Go to: `Setup → Mandatory Hardware → Frame Type`
2. Select your frame:
   - **Quad X** — if your quad frame has X configuration (most common)
   - **Quad Plus** — if it's a Plus (+) configuration
3. Click the correct icon to confirm

### 5B — Accelerometer Calibration
This calibrates the IMU (tilt/orientation sensor inside Pixhawk).

1. Go to: `Setup → Mandatory Hardware → Accel Calibration`
2. Click **Calibrate Accel**
3. Mission Planner will prompt you to place the Pixhawk in **6 different positions**:
   - Level (flat on table)
   - On its left side
   - On its right side
   - Nose down
   - Nose up
   - On its back (upside down)
4. For each position, click **Click When Done** after holding it steady for ~3 seconds
5. After all 6 positions, calibration is complete ✅

> **Tip:** Remove the Pixhawk from the drone frame temporarily for easier handling during this step.

### 5C — Compass Calibration
This calibrates the magnetometer (compass).

1. Go to: `Setup → Mandatory Hardware → Compass`
2. Make sure **Enable Compass** is checked
3. Click **Start** (or **Live Calibration**)
4. Slowly rotate the Pixhawk in all directions — **like drawing a ball in the air** — covering all axes
5. Keep rotating until the progress bars complete (usually ~60 seconds)
6. Click **Done** when prompted
7. The compass offsets will be saved ✅

> **Important:** Do this away from metal objects, motors, and power cables to avoid magnetic interference.

### 5D — Radio/RC Calibration (If Using RC Controller)
If you have a Radio Controller (Transmitter + Receiver):

1. Go to: `Setup → Mandatory Hardware → Radio Calibration`
2. Turn ON your RC transmitter
3. Click **Calibrate Radio**
4. Move all sticks and switches to their **full range** (max/min in all directions)
5. Click **Click when Done**
6. Verify all channels show green bars moving correctly ✅

> **If no RC is used:** You can skip this step and use Mission Planner or MAVLink commands to arm/control the drone.

---

## STEP 6: ESC Calibration

This ensures all 4 ESCs respond equally to throttle commands.

> ⚠️ **WARNING:** Remove all propellers before ESC calibration!

### Method — All-at-Once ESC Calibration via Mission Planner:
1. Go to: `Setup → Optional Hardware → ESC Calibration`
2. Click **Calibrate ESCs**
3. Follow prompts (it involves connecting battery at the right time)
4. The motors should beep in sequence confirming calibration ✅

### Manual Method (if Mission Planner method doesn't work):
1. Disconnect battery
2. In Mission Planner: `Config → Full Parameter List`
3. Set `ESC_CALIBRATION = 3` → Write to Pixhawk
4. Power on Pixhawk via USB → connect battery immediately
5. ESCs will enter calibration mode (long beep)
6. Disconnect battery, reset parameter to `0`

---

## STEP 7: Flight Modes Configuration

1. Go to: `Setup → Mandatory Hardware → Flight Modes`
2. Set the following recommended modes:
   | Mode # | Flight Mode | Description |
   |--------|-------------|-------------|
   | 1 | **Stabilize** | Manual, self-levels on pitch/roll |
   | 2 | **AltHold** | Holds altitude automatically |
   | 3 | **Loiter** | Holds position using GPS |
   | 4 | **Auto** | Follows a pre-planned mission |
   | 5 | **RTL** | Return to Launch (safety mode) |
   | 6 | **Land** | Auto-lands at current position |
3. Click **Save Modes** ✅

> **For your harvesting drone**, `Loiter` mode is most useful — it holds position while the arm operates.

---

## STEP 8: Battery Monitor Setup

1. Go to: `Setup → Optional Hardware → Battery Monitor`
2. Set:
   - Monitor: `Analog Voltage and Current`
   - Sensor: Select your power module (usually `Other`)
   - APM Version: `Pixhawk`
3. Set battery capacity (mAh) matching your battery (e.g., `5200` for 5200mAh)
4. Set low battery voltage warning (e.g., `3.5V per cell` → `14.0V` for 4S battery)
5. Click **Save** ✅

---

## STEP 9: GPS Setup (If GPS Module Connected)

1. Connect your GPS module to the Pixhawk's **GPS1 port**
2. In Mission Planner, go to: `Config → Full Parameter List`
3. Verify:
   - `GPS_TYPE = 1` (Auto detect)
   - `FENCE_ENABLE = 0` (disable geo-fence for now)
4. On the Mission Planner HUD, you should see GPS status improve from `No Fix → 3D Fix` when outdoors

---

## STEP 10: ArduPilot Parameters for Your Drone

Go to: `Config → Full Parameter List` and set these:

| Parameter | Value | Reason |
|-----------|-------|--------|
| `ARMING_CHECK` | `1` | Enable all pre-arm checks |
| `FS_THR_ENABLE` | `1` | Throttle failsafe enabled |
| `FS_BATT_ENABLE` | `2` | Battery failsafe → Land |
| `MOT_SPIN_ARM` | `0.1` | Spin motors slowly when armed |
| `DISARM_DELAY` | `10` | Auto-disarm after 10s idle |

Click **Write Params** after making changes.

---

## STEP 11: Raspberry Pi ↔ Pixhawk MAVLink Communication

This is critical for your autonomous fruit harvesting operations.

### Physical Connection:
- Connect **Pixhawk TELEM2 port** → **Raspberry Pi UART pins** (GPIO 14 TX, GPIO 15 RX)
- Or use **USB serial adapter** (easier): Pixhawk USB → Pi USB port

### Pixhawk Parameter Setup:
In Mission Planner → Full Parameter List:
| Parameter | Value |
|-----------|-------|
| `SERIAL2_PROTOCOL` | `2` (MAVLink 2) |
| `SERIAL2_BAUD` | `921` (921600 baud) |

### Raspberry Pi Software:
Ensure MAVProxy and DroneKit are installed on the Pi.

Test connection from Pi terminal:
```bash
mavproxy.py --master=/dev/ttyAMA0 --baudrate 921600
```

---

## STEP 12: Pre-Flight Checklist (Before First Arm)

- [ ] Propellers installed correctly (check rotation direction per motor)
- [ ] All ESCs calibrated
- [ ] Accelerometer calibrated
- [ ] Compass calibrated
- [ ] GPS has 3D fix (if flying outdoors)
- [ ] Battery voltage shown correctly in Mission Planner
- [ ] Flight mode set to **Stabilize** for first flight
- [ ] Remote controller connected and calibrated (if using RC)
- [ ] Pixhawk LED shows solid green (ready to arm)

---

## Pixhawk LED Status Guide

| LED Color/Pattern | Meaning |
|-------------------|---------|
| 🔵 Flashing Blue | Initializing |
| 🟡 Flashing Yellow | Pre-arm checks failing |
| 🟢 Solid Green | Ready to arm |
| 🟢 Flashing Green | Armed |
| 🔴 Flashing Red | Error (check Mission Planner) |
| 🔵🟢 Alternating | No GPS lock |

---

## Expected ESC Beep Codes

The **beep...beep** sound you heard from the motors is the ESC startup sequence confirming:
- ✅ ESC powered up successfully
- ✅ ESC received valid signal from Pixhawk/throttle
- ✅ ESC is in normal operating mode (not calibration mode)

This is the expected behavior — your ESCs are working correctly!

---

## Next Steps

1. **Secure the Raspberry Pi** onto the frame (use standoffs/nylon screws to prevent vibrations).
2. **Connect Pixhawk ↔ Pi** via TELEM2 or USB.
3. Follow this guide to fully configure the Pixhawk via Mission Planner.
