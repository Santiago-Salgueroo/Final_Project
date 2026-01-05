import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from play_motion2_msgs.action import PlayMotion2


class MotionClient(Node):

    def __init__(self):
        super().__init__('motion_client')

        self._client = ActionClient(
            self,
            PlayMotion2,
            '/play_motion2'
        )

    def send_motion(self, motion_name):
        self.get_logger().info(f'Sending motion: {motion_name}')

        goal = PlayMotion2.Goal()
        goal.motion_name = motion_name
        goal.skip_planning = False

        self._client.wait_for_server()
        send_goal_future = self._client.send_goal_async(goal)
        send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('Motion rejected')
            return

        self.get_logger().info('Motion accepted')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        result = future.result().result
        if result.success:
            self.get_logger().info('Motion finished successfully')
        else:
            self.get_logger().error(f'Motion failed: {result.error}')


def main():
    rclpy.init()
    node = MotionClient()

    node.send_motion('home')
    node.send_motion('wave')

    rclpy.spin(node)
    rclpy.shutdown()
