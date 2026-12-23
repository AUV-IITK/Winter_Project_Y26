import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Twist
from turtlesim_msgs.msg import Pose

K_LIN = 1.5
K_ANG = 6.0


class Controller(Node):
    def __init__(self):
        super().__init__('controller')
        self.goal = None
        self.create_subscription(Point, '/goal', self.on_goal, 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.pub = self.create_publisher(Twist, '/cmd_raw', 10)

    def on_goal(self, msg):
        self.goal = msg

    def on_pose(self, pose):
        if self.goal is None:
            return

        dx = self.goal.x - pose.x
        dy = self.goal.y - pose.y
        dist = math.hypot(dx, dy)

        target_angle = math.atan2(dy, dx)
        diff = target_angle - pose.theta
        heading_error = math.atan2(math.sin(diff), math.cos(diff))

        cmd = Twist()
        cmd.linear.x = K_LIN * dist
        cmd.angular.z = K_ANG * heading_error
        self.pub.publish(cmd)


def main():
    rclpy.init()
    rclpy.spin(Controller())
    rclpy.shutdown()
