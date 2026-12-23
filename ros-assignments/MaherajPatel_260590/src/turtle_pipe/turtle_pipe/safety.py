import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

try:
    # ROS 2 Humble re-exports Pose through the turtlesim package
    from turtlesim.msg import Pose
except ImportError:
    # ROS 2 Lyrical ships Pose in turtlesim_msgs
    from turtlesim_msgs.msg import Pose


class Safety(Node):
    def __init__(self):
        super().__init__('safety')
        self.pose = None
        # Window runs from 0 to about 11 in both x and y.
        self.x_max = 11.0
        self.y_max = 11.0
        self.margin = 1.0  # distance from a wall that counts as "near"
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.create_subscription(Twist, '/cmd_raw', self.on_cmd, 10)
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def on_pose(self, msg):
        self.pose = msg

    def on_cmd(self, msg):
        # Pass the command through unless the turtle is near a wall and
        # heading straight into it. In that case, kill the forward speed so
        # the driver can turn away instead of crashing.
        if self.pose is None:
            self.pub.publish(msg)
            return

        x, y, theta = self.pose.x, self.pose.y, self.pose.theta
        # Forward heading direction of the turtle.
        fx = math.cos(theta)
        fy = math.sin(theta)
        # Velocity of the turtle centre implied by this command.
        vx = msg.linear.x * fx
        vy = msg.linear.x * fy

        crash = False
        # Right wall.
        if x > self.x_max - self.margin and vx > 0:
            crash = True
        # Left wall.
        if x < self.margin and vx < 0:
            crash = True
        # Top wall.
        if y > self.y_max - self.margin and vy > 0:
            crash = True
        # Bottom wall.
        if y < self.margin and vy < 0:
            crash = True

        if crash:
            msg.linear.x = 0.0
            self.get_logger().debug('Safety: blocking motion into a wall')

        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(Safety())


if __name__ == '__main__':
    main()
