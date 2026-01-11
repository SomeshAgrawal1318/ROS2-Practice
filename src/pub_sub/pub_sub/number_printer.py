import rclpy
from rclpy.node import Node 

from example_interfaces.msg import Int64

# Make a class for subscriber
class NumberSubscriber(Node):

    # init method only parameter is self
    def __init__(self):
        #super init the name of the node u wanna make
        super().__init__('number_subscriber')
        #create a subscriber node use the documentation to figur out the parameters
        self.subscriber = self.create_subscription(Int64, 'number', self.listener, 10)
        #prevent unused variable warning
        self.subscriber
    # def listener callback
    def listener(self, msg):
        # self.get_logger() method use the documentaion to find the paramters again
        self.get_logger().info('I heard: "%s"' %  msg.data)

def main(args=None):
    rclpy.init(args=args)
    subscriber = NumberSubscriber()
    rclpy.spin(subscriber)
    subscriber.destroy_node()
    rclpy.shutdown()

# def main(args=None):
    #initialize rclpy
    #initialize subscriber object
    #spin the node
    #destroy the node
    #shutdown rclpy
if __name__ == '__main__':
    main()
#call main function 