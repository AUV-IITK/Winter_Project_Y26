import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose

MIN_BOUND = 0.8
MAX_BOUND = 10.2


class Safety(Node):
    def __init__(self):
        super().__init__('safety')
        self.pose = None
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.create_subscription(Twist, '/cmd_raw', self.on_cmd, 10)
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def on_pose(self, msg):
        self.pose = msg

    def on_cmd(self, msg):
        out = Twist()
        out.linear.x = msg.linear.x
        out.angular.z = msg.angular.z

        if self.pose is not None:
            vx = msg.linear.x * math.cos(self.pose.theta)
            vy = msg.linear.x * math.sin(self.pose.theta)

            hitting_left = self.pose.x <= MIN_BOUND and vx < 0
            hitting_right = self.pose.x >= MAX_BOUND and vx > 0
            hitting_bottom = self.pose.y <= MIN_BOUND and vy < 0
            hitting_top = self.pose.y >= MAX_BOUND and vy > 0

            if hitting_left or hitting_right or hitting_bottom or hitting_top:
                out.linear.x = 0.0

        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(Safety())
    rclpy.shutdown()
