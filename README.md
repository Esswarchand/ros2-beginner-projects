# ROS 2 Beginner Projects

A collection of beginner-friendly ROS 2 projects to learn robotics programming.

## Projects

### 1. Simple Chat (Publisher-Subscriber)
A basic ROS 2 Hello World project with publisher and subscriber nodes.

**Features:**
- Talker node publishes messages every second
- Listener node subscribes and prints messages
- Replier node for challenge task

### 2. TurtleSim Controller
Control a turtle in TurtleSim using keyboard and automated shape drawing.

**Features:**
- Keyboard teleoperation (WASD controls)
- Automated shape drawing (square, triangle, circle, spiral)
- Interactive menu system

### 3. Battery Monitor (Coming Soon)
Simulate a robot battery system with charging actions.

## Requirements

- ROS 2 Humble Hawksbill (Ubuntu 22.04)
- Python 3.10
- turtlesim package

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/ros2-beginner-projects.git
cd ros2-beginner-projects

# Build each package
colcon build --packages-select simple_chat
colcon build --packages-select turtle_controller

# Source the workspace
source install/setup.bash
