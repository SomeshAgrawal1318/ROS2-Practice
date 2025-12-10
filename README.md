

# ROS2 Practice Workspace (Humble Hawksbill)

![ROS2 Humble](https://img.shields.io/badge/ROS2-Humble-blue.svg) ![Python](https://img.shields.io/badge/Python-3.10-yellow.svg) ![Build](https://img.shields.io/badge/build-colcon-green.svg)

This repository serves as a portfolio of practice packages created while learning **ROS2 Humble**. All examples are written in **Python (`rclpy`)** and cover core concepts such as publishers, subscribers, services, parameters, and custom interfaces.

Each package in this workspace was developed as a solution to specific **practice challenges** generated to test understanding of ROS2 fundamentals.

## 📁 Directory Structure

```text
src/
├── pub_sub/                # Basic Publisher & Subscriber implementation
├── parameters_practice/    # Parameters, dynamic callbacks, and launch files
├── led_controller/         # Service Server & Client (SetBool)
└── custom_interfaces/      # Custom msg/srv interface definitions
```

## 🛠️ Prerequisites

*   **OS:** Ubuntu 22.04 LTS (Jammy Jellyfish)
*   **ROS Version:** ROS2 Humble Hawksbill
*   **Language:** Python 3.10
*   **Build Tool:** Colcon

## 🚀 How to Build

1.  Navigate to your workspace root:
    ```bash
    cd ~/ros2_ws  # or your workspace name
    ```
2.  Build the packages:
    ```bash
    colcon build
    ```
3.  Source the overlay:
    ```bash
    source install/setup.bash
    ```

---

## 📦 Packages & Practice Challenges

Below are the descriptions of the challenges solved in this repository and instructions on how to run them.

### 1️⃣ Publisher & Subscriber (`pub_sub`)

**The Challenge:**
Create a publisher that generates a random integer (20–30) every 2 seconds on topic `/number`. Create a subscriber that prints the value and logs if it is EVEN or ODD.

**Implementation Details:**
*   Uses `example_interfaces/msg/Int64`.
*   Nodes run in separate executables.

**Run Examples:**
```bash
# Terminal 1
ros2 run pub_sub number_publisher

# Terminal 2
ros2 run pub_sub number_subscriber
```

---

### 2️⃣ Service Server & Client (`led_controller`)

**The Challenge:**
Implement a Service Server using `example_interfaces/srv/SetBool` to control an internal LED state.
*   **Server:** Maintains state (True/False). Returns success message.
*   **Client:** Accepts CLI arguments (`on` / `off`) and sends the request.

**Run Examples:**
```bash
# Terminal 1: Start Server
ros2 run led_controller led_server

# Terminal 2: Send Request
ros2 run led_controller led_client on
# Output: "LED turned ON"

ros2 run led_controller led_client off
# Output: "LED turned OFF"
```

---

### 3️⃣ Custom Interfaces (`custom_interfaces`)

**The Challenge:**
Practice the full pipeline of creating custom messages, modifying `CMakeLists.txt`/`package.xml`, and importing them in Python.

**Message Definition (`Student.msg`):**
```text
string name
int32 age
float32 gpa
```

**Implementation Details:**
*   **Publisher:** Publishes a hardcoded `Student` message every second.
*   **Subscriber:** Listens and prints formatted student data.

**Run Examples:**
```bash
# Verify Interface
ros2 interface show custom_interfaces/msg/Student

# Run Nodes (After building)
ros2 run custom_interfaces student_publisher
ros2 run custom_interfaces student_listener
```

---

### 4️⃣ Parameters & Callbacks (`parameters_practice`)

**The Challenge:**
Create a node `temperature_monitor` that demonstrates dynamic parameter usage.
*   **Parameters:** `warning_threshold` (double), `unit` (string: "C" or "F").
*   **Logic:** Generate random temp. If `unit` is "F", convert it. If temp > threshold, print **WARNING**.
*   **Callbacks:** Reject invalid units or negative thresholds dynamically.

**Run Examples:**
```bash
# Run the node
ros2 run parameters_practice temperature_monitor

# Dynamic Updates (in another terminal)
ros2 param set /temperature_monitor unit "F"
ros2 param set /temperature_monitor warning_threshold 100.0
```

**Launch File Challenge:**
A launch file is included to start the node with pre-configured parameters (`unit="F"`, `warning_threshold=104.0`).
```bash
ros2 launch parameters_practice temperature_launch.py
```

---

## 📚 Concepts Covered

This workspace demonstrates proficiency in the following ROS2 areas:

*   ✅ **ROS2 Python Client Library (`rclpy`)**
*   ✅ **Node Communication:** Topics (Pub/Sub) & Services (Client/Server)
*   ✅ **Interface Management:** Creating and building custom `.msg` and `.srv` files
*   ✅ **Parameter Server:** Declaration, retrieval, and `add_on_set_parameters_callback` validation
*   ✅ **Launch System:** Starting nodes with configuration via Python launch files
*   ✅ **Package Structure:** Adhering to ROS2 best practices (`package.xml`, `setup.py`)
