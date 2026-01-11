import rclpy 
from rclpy.action import ActionServer
from rclpy.node import Node 
from washcycle_action_interfaces.action import WashCycle

class WashCycleClient(Node):

    def __init__(self):
        super().__init__('washing_action_client')
        self._action_client = rclpy.action.ActionClient(self, WashCycle, 'washcycle_action')
    def send_goal(self, wash_mode):
        goal_msg = WashCycle.Goal()
        goal_msg.wash_mode = wash_mode
        self._action_client.wait_for_server()

        self._send_goal_future = self._action_client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        response = self.future.result().result

        self.get_logger().info(f'{result.message}')

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback

        
        self.get_logger().info(f" time elapse {feedback.time_elapsed_sec} current state {feedback.current_stage}")



def main(args=None):
    rclpy.init(args=args)

    action_client = WashCycleClient()
    action_client.send_goal("Quick")
    rclpy.spin(action_client)


if __name__ == '__main__':
    main()
