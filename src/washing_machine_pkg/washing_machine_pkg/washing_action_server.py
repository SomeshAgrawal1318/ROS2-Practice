import rclpy 
from rclpy.action import ActionServer
from rclpy.node import Node 
import time
from washcycle_action_interfaces.action import WashCycle
from rclpy.action.server import GoalResponse
class WashCycleAction(Node):

    def __init__(self):
        super().__init__('washcycle_action_server')
        self.wash_cycle = rclpy.action.ActionServer(
            self, WashCycle, 'washcycle_action',
            # callback_group=ReentrantCallbackGroup(),
            execute_callback=self.execute_callback,
            goal_callback= self.goal_callback)

        self.wash_types = {
            'Quick': 20,
            'Normal': 30,
            'Heavy' : 40}

    def goal_callback(self, goal_request):
        if goal_request.wash_mode not in self.wash_types.keys():
            return GoalResponse.REJECT
        return GoalResponse.ACCEPT

    def execute_callback(self, goal_handle):
        self.get_logger().info('Wash Cycle starting')
        feedback = WashCycle.Feedback()
        feedback_msg = {
            "mode": "Filling",
            "time": 1 
        }
        #wash cycle dict with durations for different modes
        processes = ["Filling", "Washing", "Rinsing", "Spinning"]
        # After every major proces the feedback should change and every second
        #feedback shoud be published ever second
        process_duration = self.wash_types[goal_handle.request.wash_mode]//4

        for i in range(4):
            feedback_msg['mode'] = processes[i]
            for j in range(process_duration):
                self.get_logger().info(f"Feedback: Mode {feedback_msg['mode']} time elapsed : {feedback_msg['time']}")
                feedback.time_elapsed_sec = feedback_msg['time']
                feedback.current_stage = feedback_msg['mode']
                
                goal_handle.publish_feedback(feedback)
                time.sleep(1)
                feedback_msg['time'] += 1
                
        goal_handle.succeed()
        result = WashCycle.Result()
        result.success = True
        result.final_state = feedback_msg['mode']
        result.message = "Wash Successfull Please collect your clothes"
        return result
def main(args=None):
    rclpy.init(args=args)

    washcycle_action_server = WashCycleAction()

    rclpy.spin(washcycle_action_server)


if __name__ == '__main__':
    main()