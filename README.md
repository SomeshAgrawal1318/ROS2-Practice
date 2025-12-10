ROS2 Practice Workspace (Humble Hawksbill)

This repository contains my practice ROS2 packages created while learning the ROS2 Humble Beginner Tutorials.
All examples use Python (rclpy) and cover publishers, subscribers, services, parameters, and custom interfaces. I'm also including the questions I made ChatGpt to generate for me as practice and the packages are written as the solutions to those questions. 

📁 Directory Structure
src/
├── pub_sub/                # publisher & subscriber practice
├── parameters_practice/    # parameters + dynamic parameter callback example
├── led_controller/         # service server + client practice (SetBool)
└── custom_interfaces/      # custom msg/srv interface definitions


Each package is a standalone ROS2 package and can be built/run individually.

🚀 How to Build
cd <your_workspace>
colcon build
source install/setup.bash

1️⃣ Publisher and Subscriber (pub_sub)

Question:
Create a ROS2 Python package that publishes a random integer between 20 and 30 every 2 seconds on a topic named /number.
Create a subscriber node that listens to /number, prints the received value, and logs whether it is even or odd.

Requirements:

Use example_interfaces/msg/Int64

Publisher publishes every 2 seconds

Subscriber prints:

“Received number: X”

“Number is EVEN/ODD”

Both nodes run in separate executables

2️⃣ Service and Client (led_controller) — Using SetBool.srv

Question:
Create a service server using example_interfaces/srv/SetBool named /set_led.
The server maintains an internal boolean LED state:

True → LED ON

False → LED OFF

When a client sends a request:

Update the LED state

Log: “LED turned ON” or “LED turned OFF”

Return:

success = True

message = "LED is now ON/OFF"

Create a client that accepts the command-line argument:

on / off


Examples:

ros2 run led_controller led_client on
ros2 run led_controller led_client off


The client prints the server response.

3. Customer interfaces
3. Custom Interfaces (Messages) Practice Question

Goal: Practice creating and using custom ROS2 message types and working with interface build steps.

Task

Create a new ROS2 package named more_interfaces (similar to the ROS2 tutorials).

Inside the package, create a msg/ directory and add a custom message file:

Student.msg

string name
int32 age
float32 gpa


Update package.xml and CMakeLists.txt to enable message generation (as done in the official tutorials).

Implement two Python nodes:

student_publisher.py — publishes one hardcoded Student message every second

student_listener.py — subscribes and prints the message in a formatted way

Build the workspace, source it, and run both nodes.

Skills Practiced

Creating and using custom .msg interfaces

Updating ROS2 build configuration

Importing auto-generated message modules in Python

Publisher/subscriber communication using custom message types


4. parameters
🧪 Practice Question — ROS2 Parameters (Python)
Task

Create a ROS2 Python node named temperature_monitor that demonstrates parameter declaration, use, and dynamic updates.

1. Declare Parameters on Startup

Your node must declare:

warning_threshold  (double, default = 40.0)
unit               (string, default = "C")

2. Node Behavior

Every 1 second, the node should:

Generate a random temperature between 20–60°C

Convert the value to Fahrenheit only if unit == "F"

Print the current temperature

If the temperature exceeds warning_threshold, print a WARNING message

3. Support Dynamic Parameter Updates

Your node must react live to parameter changes using:

ros2 param set /temperature_monitor unit "F"
ros2 param set /temperature_monitor warning_threshold 100.0

4. Required Implementation Details

Your node should include:

Parameter declaration using self.declare_parameter()

Parameter retrieval using self.get_parameter()

A periodic timer callback

Optional: A parameter validation callback using
add_on_set_parameters_callback(), rejecting invalid values:

Reject:

Any unit value not "C" or "F"

Any warning_threshold that is not positive

5. Extra Challenge (Optional)

Create a launch file that:

Sets unit to "F"

Sets warning_threshold to 104.0

Starts the temperature_monitor node automatically


▶️ How to Run Examples
Publisher Node (pub_sub package)
ros2 run pub_sub number_publisher

Service Server (led_controller package)
ros2 run led_controller led_server

Parameter Node (parameters_practice)
ros2 run parameters_practice temperature_monitor

🧩 Custom Interfaces Example

The custom_interfaces package defines custom messages and services.

After building:

ros2 interface show custom_interfaces/msg/<MessageName>

📚 Topics Covered

✔ ROS2 Python nodes (rclpy)
✔ Publishers & Subscribers
✔ Services & Clients
✔ Custom Interfaces (.msg/.srv)
✔ Parameters & dynamic parameter callbacks
✔ Launch files
✔ Good ROS2 package structure

📜 Requirements

ROS2 Humble

Python 3.10

colcon

Ubuntu 22.04