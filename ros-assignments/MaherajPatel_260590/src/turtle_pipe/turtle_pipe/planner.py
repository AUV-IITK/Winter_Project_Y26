import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point

try:
    from turtlesim.msg import Pose
except ImportError:
    from turtlesim_msgs.msg import Pose

STAR = [(5.5, 9.0), (3.4, 2.7), (8.9, 6.6), (2.1, 6.6), (7.6, 2.7)]


class Planner(Node):
    def __init__(self):
        super().__init__('planner')
        self.i = 0
        self.pub = self.create_publisher(Point, '/goal', 10)
        self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)

    def on_pose(self, p):
        x, y = STAR[self.i]
        if abs(p.x - x) < 0.1 and abs(p.y - y) < 0.1:
            self.i = (self.i + 1) % len(STAR)
            x, y = STAR[self.i]
        self.pub.publish(Point(x=x, y=y))


def main():
    rclpy.init()
    rclpy.spin(Planner())


if __name__ == '__main__':
    main()
