import math

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class RobotDynamicTFBroadcaster(Node):
    """
    Publishes a dynamic transform map -> base_link to simulate a moving robot.

    Motion model:
      x(t) = v * t
      yaw(t) = w * t

    where:
      v = forward speed (m/s)
      w = yaw rate (rad/s)
    """

    def __init__(self):
        super().__init__('robot_dynamic_tf_broadcaster')

        # TF broadcaster
        self._br = TransformBroadcaster(self)

        # Motion parameters (tune these)
        self._v = 0.20        # meters/second
        self._w = 0.10        # radians/second

        # Time reference for smooth motion (avoid jumps)
        self._t0 = self.get_clock().now()

        # Publish at 10 Hz
        self._timer = self.create_timer(0.1, self._on_timer)

        self.get_logger().info('Publishing dynamic TF: map -> base_link at 10 Hz')

    def _on_timer(self):
        now = self.get_clock().now()

        # Elapsed time in seconds (ROS time, not system time)
        dt = (now - self._t0).nanoseconds * 1e-9

        # Compute pose in map frame
        x = self._v * dt
        y = 0.0
        z = 0.0

        yaw = self._w * dt

        # Convert yaw (rotation about Z) to quaternion
        # qx=qy=0 for pure yaw rotation
        qx = 0.0
        qy = 0.0
        qz = math.sin(yaw / 2.0)
        qw = math.cos(yaw / 2.0)

        t = TransformStamped()
        t.header.stamp = now.to_msg()
        t.header.frame_id = 'map'
        t.child_frame_id = 'base_link'

        t.transform.translation.x = float(x)
        t.transform.translation.y = float(y)
        t.transform.translation.z = float(z)

        t.transform.rotation.x = float(qx)
        t.transform.rotation.y = float(qy)
        t.transform.rotation.z = float(qz)
        t.transform.rotation.w = float(qw)

        self._br.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)
    node = RobotDynamicTFBroadcaster()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()




