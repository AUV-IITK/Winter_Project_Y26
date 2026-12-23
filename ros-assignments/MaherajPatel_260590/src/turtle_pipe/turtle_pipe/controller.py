import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, Point

try:
    from turtlesim.msg import Pose
except ImportError:
    from turtlesim_msgs.msg import Pose


class Controller(Node):
    def __init__(self):
        super().__init__('controller')
        self.pose = None
        self.goal = None
        # Gains: speed proportional to distance, turn rate proportional
        # to heading error.
        self.k_speed = 1.5
        self.k_turn = 4.0
        self.max_speed = 2.0
        self.max_turn = 4.0
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.create_subscription(Point, '/goal', self.on_goal, 10)
        self.pub = self.create_publisher(Twist, '/cmd_raw', 10)
        # Run the control loop at 20 Hz.
        self.timer = self.create_timer(0.05, self.control_loop)

    def on_pose(self, msg):
        self.pose = msg

    def on_goal(self, msg):
        self.goal = msg

    def control_loop(self):
        if self.pose is None or self.goal is None:
            return

        dx = self.goal.x - self.pose.x
        dy = self.goal.y - self.pose.y
        dist = math.hypot(dx, dy)

        # Desired heading toward the goal.
        desired_heading = math.atan2(dy, dx)
        # Signed heading error, kept between -pi and pi.
        error = desired_heading - self.pose.theta
        error = math.atan2(math.sin(error), math.cos(error))

        msg = Twist()
        msg.linear.x = float(min(dist * self.k_speed, self.max_speed))
        msg.angular.z = float(max(min(error * self.k_turn, self.max_turn),
                                  -self.max_turn))
        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(Controller())


if __name__ == '__main__':
    main()
