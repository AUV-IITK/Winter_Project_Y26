# AUV Winter Project Week 2
## Part 1
### Contents
1. Screenshot of the turtlesim being loaded 

### Answers to the questions asked
1. /turtle1/cmd_vel : geometry_msgs/msg/Twist
2. /turtle1/pose : turtlesim_msgs/msg/Pose

![RQt Graph of Part 1](Part%201/Task%201.png)

---

## Part 2
### Contents
1. Video showing that the turtle is not crashing
2. RQt Graph
3. safety.py code

### RQt Graph
![RQt Graph of Part 2](Part%202/RQt%20Graph.png)

### Code
[Code of safety.py](Part%202/safety.py)

### Demo
[Demo Video](Part%202/Part%202%20video.webm)

### Executables
1. turtle_pipe safety

### Commands Used
After sourcing ros in all terminals using `source /opt/ros/lyrical/setup.bash`
1. Terminal 1: `ros2 run turtlesim turtlesim_node`
2. Terminal 2:
```
cd ~/ros2_ws
colcon build --packages-select turtle_pipe --symlink-install
source ~/ros2_ws/install/setup.bash
ros2 run turtle_pipe safety
```

3. Terminal 3: `ros2 run turtlesim turtle_teleop_key --ros-args -r /turtle1/cmd_vel:=/cmd_raw`
---
## Part 3
### Contents
1. RQt Graph
2. Screenshot of the Star
3. controller.py code

### RQt Graph
![RQt Graph of Part 3](Part%203/RQt%20Graph.png)

### Star
![View Star](Part%203/Star.png)

### Code
[Controller.py Code](Part%203/controller.py)

### Executables
1. turtle_pipe safety
2. turtle_pipe controller
3. turtle_pipe planner

### Commands Used
After sourcing ros in all terminals using `source /opt/ros/lyrical/setup.bash`
1. Terminal 1: `ros2 run turtlesim turtlesim_node`
2. Terminal 2:
```
cd ~/ros2_ws
colcon build --packages-select turtle_pipe --symlink-install
source ~/ros2_ws/install/setup.bash
ros2 run turtle_pipe planner
```
3. Terminal 3:
```
source ~/ros2_ws/install/setup.bash
ros2 run turtle_pipe safety
```
4. Terminal 4:
```
source ~/ros2_ws/install/setup.bash
ros2 run turtle_pipe controller
```
