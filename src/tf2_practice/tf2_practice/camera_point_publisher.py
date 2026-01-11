from geometry_msgs.msg import PointStamped
import rclpy
from rclpy.node import Node

class CameraPointPublisher(Node):
   
    def __init__(self):

        super().__init__('camera_point_publsiher')
        self.pub = self.create_publisher(PointStamped, '/camera/detection_point', 10)
        self.timer = self.create_timer(0.5, self.on_timer)

    def on_timer(self):

        ps = PointStamped()
        ps.header.stamp = self.get_clock().now().to_msg()
        ps.header.frame_id = 'camera_link'
        ps.point.x = 1.0
        ps.point.y = 0.0
        ps.point.z = 0.0
        self.pub.publish(ps)
    
def main():
    rclpy.init()
    node = CameraPointPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    rclpy.shutdown()

if __name__ == '__main__':
    main()



