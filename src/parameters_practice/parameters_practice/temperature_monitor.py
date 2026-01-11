import rclpy
from rclpy.node import Node
import random


class TemperatureMonitor(Node):

    def __init__(self):
        super().__init__("temperature_monitor")
        self.declare_parameter('warning_threshold', 40.0)
        self.declare_parameter('unit', 'C')
        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        self.warning_threshold = self.get_parameter('warning_threshold').get_parameter_value().double_value
        self.unit = self.get_parameter('unit').get_parameter_value().string_value
        temp = random.randint(20,60)

        if temp > self.warning_threshold:
            self.get_logger().info(f"Warning the temperature today exceed the threshold")

        if self.unit == "F":
            temp = temp*(9/5) + 32

        self.get_logger().info(f"Temperature today {temp}")
        unit_new = rclpy.parameter.Parameter(
            'unit',
            rclpy.Parameter.Type.STRING,
            'C'
        )
        threshold_new = rclpy.parameter.Parameter(
            'warning_threshold',
            rclpy.Parameter.Type.DOUBLE,
            40.0
        )
        all_new_parameters = [unit_new, threshold_new]
        self.set_parameters(all_new_parameters)


def main():
    rclpy.init()
    node = TemperatureMonitor()
    rclpy.spin(node)

if __name__ == '__main__':
    main()