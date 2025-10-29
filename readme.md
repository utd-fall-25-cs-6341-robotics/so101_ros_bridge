# SO-101 ROS Bridge

This script subscribes to `JointState` messages (e.g., published from Isaac Sim) and sends to the SO-101 robot using the `LeRobot` package. 

## Usage
```bash
# make it executable
chmod +x so101_ros_bridge.py

# source your ros environment
source /opt/ros/jazzy/setup.bash

# run the script
python so101_ros_bridge.py
```
