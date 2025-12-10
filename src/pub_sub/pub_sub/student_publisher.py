import rclpy
from rclpy.node import Node 

from custom_interaces.msg import Student

class StudentPublisher(Node):

    def __init__(self):
        super().__init__('student_publisher')
        self.publisher_ = self.create_publisher(Student,'student', 10)
        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.student = Student()
        self.student.name = "Somesh"
        self.student.age = 19
        self.student.gpa = 5.0
    
    def timer_callback(self):
        self.publisher_.publish(self.student)
        self.get_logger().info('Publishing: "%s"' % self.student.name)


def main(args=None):
    rclpy.init(args=args)
    student_publisher = StudentPublisher()
    rclpy.spin(student_publisher)
    student_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()