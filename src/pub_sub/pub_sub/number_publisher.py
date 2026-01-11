import rclpy
from rclpy.node import Node 

from example_interfaces.msg import Int64
import random

class NumPublisherNode(Node):
    def __init__(self):
        super().__init__("Num_publisher")
        self.num_publisher = self.create_publisher(Int64, "number", 10)
        self.number_timer = self.create_timer(2.0, self.publish_numbers)
    def publish_numbers(self):
        num = random.randint(20,30)
        msg = Int64()
        msg.data = num
        self.num_publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = NumPublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
