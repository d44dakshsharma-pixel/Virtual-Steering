# Virtual Steering

A project that turns a smartphone into a virtual steering wheel and pedal controller for racing games such as Forza Horizon.

The phone streams sensor data through Phyphox, Python processes the data, and a virtual Xbox controller created using vgamepad sends the resulting inputs to the game.

---

# Features

* Smartphone-based steering wheel
* Smartphone-based throttle and brake control
* Virtual Xbox controller output
* Wireless communication over Wi-Fi
* Drift-free steering
* No calibration required during gameplay
* Built entirely with Python and phone sensors

---

# Motivation

The original goal was simple:

> Can a smartphone be used as a steering wheel for Forza?

Instead of purchasing a physical racing wheel, I wanted to explore whether the sensors already present in a modern smartphone could be used to create a practical virtual steering system.

What started as a small experiment gradually became an exercise in sensor processing, coordinate systems, networking, and first-principles problem solving.

---

# System Architecture

Phone Sensors
↓
Phyphox
↓
HTTP Data Streaming
↓
Python Processing
↓
vgamepad Virtual Xbox Controller
↓
Forza Horizon

---

# Evolution of the Project

## Version 1: Inclination-Based Steering

The first implementation used phone inclination to determine steering position.

### Advantages

* Extremely simple
* No integration required

### Problems

* Steering felt delayed
* Motion was not smooth enough
* Responsiveness was poor during quick steering corrections

Although functional, the experience did not feel natural while driving.

---

## Version 2: Gyroscope-Based Steering

The project was redesigned to use gyroscope measurements instead.

The gyroscope provided angular velocity, which was integrated over time to estimate steering angle.

### Advantages

* Smooth steering
* Fast response
* Much better driving experience

### Problems

* Drift accumulated over time
* Periodic recalibration was required
* Small sensor errors accumulated continuously

The steering felt significantly better, but the long-term stability problem remained.

---

## Version 3: Full Sensor Investigation

To eliminate drift, a custom Phyphox experiment was created.

The experiment streamed:

* Gyroscope
* Accelerometer
* Gravity sensor

simultaneously.

This allowed direct inspection of all sensor outputs while holding the phone in the intended steering-wheel orientation.

During this phase:

* Coordinate systems were mapped
* Sensor axes were identified
* Steering-wheel motion was analyzed geometrically

---

## Version 4: Gravity Vector Decomposition

The key insight came from examining the physical constraints of a steering wheel.

A steering wheel rotates primarily within a fixed plane.

Because of this, the gravity vector alone contains enough information to determine both steering position and pedal position.

### Steering

Steering is calculated using the gravity vector projected onto the phone's X-Y plane.

angle = atan2(gravityY, gravityX)

This provides an absolute steering angle.

### Throttle and Brake

Throttle and brake are derived from the gravity vector's Z component.

As the wheel is tilted forward or backward, gravity contributes to the Z-axis.

The pedal angle is calculated from:

angle = acos(gravityZ / g)

with the neutral position centered around 90°.

---

# Final Result

The final implementation uses only the gravity sensor.

Advantages:

* No gyroscope integration
* No drift
* No recalibration
* Simpler architecture
* Fewer moving parts
* Improved reliability

The final solution turned out to be significantly simpler than the earlier approaches.

---

# Technologies Used

* Python
* Requests
* vgamepad
* Phyphox
* Smartphone Gravity Sensor

---

# Installation

Clone the repository:

```bash
git clone https://github.com/d44dakshsharma-pixel/Virtual-Steering.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the phone IP address in the Python script.

Start the Phyphox experiment and enable remote access.

Run:

```bash
python controller.py
```

---

# Future Improvements

* Adjustable steering sensitivity
* Steering smoothing
* Calibration utility
* GUI application
* Mobile application
* Support for additional racing games

---

# Lessons Learned

The most important lesson from this project was that understanding the physical system is often more valuable than adding complexity.

The project evolved from inclination-based steering, to gyroscope integration, and finally to a solution based entirely on basic vector decomposition.

A solution that ultimately came from understanding the geometry of the problem rather than adding more processing.

---

# Author

Daksh Sharma