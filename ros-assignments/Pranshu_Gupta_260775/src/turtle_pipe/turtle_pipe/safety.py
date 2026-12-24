import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim_msgs.msg import Pose
import math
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
        # TODO: near a wall and heading into it? change msg here
        right_collision = ((((11-self.pose.x)-(((msg.linear.x)*math.cos(self.pose.theta))))<0.1))
        left_collision = ((((self.pose.x)+((msg.linear.x)*math.cos(self.pose.theta)))<0.1))
        top_collision = ((((11-self.pose.y)-((msg.linear.x)*math.sin(self.pose.theta)))<0.1))
        bottom_collision = ((((self.pose.y)+((msg.linear.x)*math.sin(self.pose.theta)))<0.1))
        if ((right_collision==True) or (left_collision==True) or (top_collision==True) or (bottom_collision==True)):
            msg.linear.x=0.0
        self.pub.publish(msg)

def main():
    rclpy.init()
    rclpy.spin(Safety())