import rclpy
from rclpy.node import Node

from geometry_msgs.msg import PointStamped
from tf2_ros import Buffer, TransformListener
from tf2_ros import LookupException, ConnectivityException, ExtrapolationException

from tf2_geometry_msgs import do_transform_point


class PointTransformListener(Node):
    """
    Subscribes to a PointStamped in camera_link and transforms it into map frame.
    """

    def __init__(self):
        super().__init__('point_transform_listener')

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.sub = self.create_subscription(
            PointStamped,
            '/camera/detection_point',
            self._on_point,
            10
        )

        self.get_logger().info("Listening to /camera/detection_point and transforming to frame map")

    def _on_point(self, msg: PointStamped):
        # We want: map <- camera_link at the timestamp of the point
        target_frame = 'map'
        source_frame = msg.header.frame_id

        try:
            transform = self.tf_buffer.lookup_transform(
                target_frame,
                source_frame,
                msg.header.stamp,
                rclpy.time.Time()
            )

            point_in_map = do_transform_point(msg, transform)

            self.get_logger().info(
                f"Point in {target_frame}: "
                f"x={point_in_map.point.x:.3f}, "
                f"y={point_in_map.point.y:.3f}, "
                f"z={point_in_map.point.z:.3f} "
                f"(from {source_frame})"
            )

        except (LookupException, ConnectivityException, ExtrapolationException) as e:
            # Normal at startup or if TF publishers are down.
            self.get_logger().warn(f"TF transform unavailable: {str(e)}")


def main(args=None):
    rclpy.init(args=args)
    node = PointTransformListener()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
