import rclpy
from rclpy.node import Node 

from custom_interaces.msg import Student

class StudentSubscriber(Node):

    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            Student, 
            'student',
            self.listener_callback,
            10)
        self.subscription

    def listener_callback(self, student):
        self.get_logger().info(f'I heard: {student.name} {student.age} {student.gpa}')

    
def main(args=None):
    rclpy.init(args=args)

    student_subscriber = StudentSubscriber()

    rclpy.spin(student_subscriber)

    student_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()