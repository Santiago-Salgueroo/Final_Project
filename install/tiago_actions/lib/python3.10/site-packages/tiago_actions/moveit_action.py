import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from moveit_msgs.action import MoveGroup
from moveit_msgs.msg import MotionPlanRequest, Constraints, JointConstraint


class MoveItActionClient(Node):

    def __init__(self):
        super().__init__('moveit_action_client')

        self.client = ActionClient(self, MoveGroup, '/move_action')
        self.get_logger().info('⏳ Waiting for MoveIt action server...')
        self.client.wait_for_server()
        self.get_logger().info('✅ Connected to /move_action')

        self.send_goal()

    def send_goal(self):
        goal = MoveGroup.Goal()
        req = MotionPlanRequest()
        req.group_name = 'arm'

        req.allowed_planning_time = 5.0
        req.max_velocity_scaling_factor = 0.2
        req.max_acceleration_scaling_factor = 0.2

        jc = JointConstraint()
        jc.joint_name = 'arm_1_joint'
        jc.position = 0.01
        jc.tolerance_above = 0.1
        jc.tolerance_below = 0.1
        jc.weight = 1.0

        constraints = Constraints()
        constraints.joint_constraints.append(jc)
        req.goal_constraints.append(constraints)

        goal.request = req

        self.get_logger().info('📤 Sending goal to MoveIt...')

        send_goal_future = self.client.send_goal_async(
            goal,
            feedback_callback=self.feedback_cb
        )
        send_goal_future.add_done_callback(self.goal_response_cb)

    def goal_response_cb(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('❌ Goal rejected')
            rclpy.shutdown()
            return

        self.get_logger().info('✅ Goal accepted, waiting for result...')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_cb)

    def result_cb(self, future):
        result = future.result().result
        self.get_logger().info('🏁 Motion finished')
        rclpy.shutdown()

    def feedback_cb(self, feedback):
        self.get_logger().info('🔄 Executing trajectory...')


def main():
    rclpy.init()
    node = MoveItActionClient()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
