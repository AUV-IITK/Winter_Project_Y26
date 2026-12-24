import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Twist
from turtlesim_msgs.msg import Pose
import math


class Controller(Node):
    def __init__(self):
        super().__init__('controller')

        self.pose = None
        self.goal = None

        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.create_subscription(Point, '/goal', self.on_goal, 10)

        self.pub = self.create_publisher(Twist, '/cmd_raw', 10)

    def on_pose(self, msg):
        self.pose = msg
        self.control()

    def on_goal(self, msg):
        self.goal = msg

    def control(self):
        if self.pose is None or self.goal is None:
            return

        dx = self.goal.x - self.pose.x
        dy = self.goal.y - self.pose.y

        distance = math.sqrt(dx**2 + dy**2)

        desired_theta = math.atan2(dy, dx)

        error = desired_theta - self.pose.theta

        # Normalize heading error to [-pi, pi]
        error = math.atan2(math.sin(error), math.cos(error))

        cmd = Twist()

        # Proportional control
        cmd.linear.x = float(0.5 * distance)
        cmd.angular.z = float(4.0 * error)

        # Stop when sufficiently close to the goal
        if distance < 0.1:
            cmd.linear.x = 0.0
            cmd.angular.z = 0.0

        self.pub.publish(cmd)


def main():
    rclpy.init()
    node = Controller()

    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()