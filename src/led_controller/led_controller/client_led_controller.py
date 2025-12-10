import sys

from example_interfaces.srv import SetBool
import rclpy
from rclpy.node import Node

class LedControllerClient(Node):

    def __init__(self):
        super().__init__('led_controller_client')
        self.cli = self.create_client(SetBool, 'led_control')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger.info('service not available, waiting again...')
        self.req = SetBool.Request()

    def send_request(self, data):
        self.req.data = data
        return self.cli.call_async(self.req)

def main():
    rclpy.init()
    client = LedControllerClient()
    future = client.send_request(eval(sys.argv[1]))
    rclpy.spin_until_future_complete(client, future)
    response= future.result()
    client.get_logger().info(
        '%s' % (response.message)
    )
    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()