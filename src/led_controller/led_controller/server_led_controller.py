from example_interfaces.srv import SetBool
import rclpy
from rclpy.node import Node 

class LedControllerServer(Node):

    def __init__(self):
        super().__init__('led_controller_server')
        self.srv = self.create_service(SetBool, 'led_control', self.led_control_callback)

    def led_control_callback(self, request, response):
        if request.data == True:
            self.get_logger().info('LED turned ON\n')
            response.success = True
            response.message = "Request Success LED turned on"
        if request.data == False:
            self.get_logger().info('LED turned OFF')
            response.success = True
            response.message = "Request Success LED turned OFF"
        
        return response

def main():
    rclpy.init()
    led_controller = LedControllerServer()
    rclpy.spin(led_controller)
    rclpy.shutdown()

if __name__ == '__main__':
    main()