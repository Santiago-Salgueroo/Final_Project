import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

class GripperClient(Node):
    def __init__(self):
        # Nombre único que se mantiene vivo durante todo el proceso
        super().__init__('gripper_manager')
        self.client = ActionClient(
            self,
            FollowJointTrajectory,
            '/gripper_controller/follow_joint_trajectory'
        )
        self.client.wait_for_server()

    def move_gripper(self, open_gripper: bool):
        traj = JointTrajectory()
        traj.joint_names = ['gripper_left_finger_joint', 'gripper_right_finger_joint']

        point = JointTrajectoryPoint()
        # Valores de posición
        point.positions = [0.62, 0.95] if open_gripper else [0.02, 0.02]
        point.time_from_start.sec = 2
        traj.points.append(point)

        goal = FollowJointTrajectory.Goal()
        goal.trajectory = traj

        # Enviamos y esperamos el resultado de forma controlada
        send_goal_future = self.client.send_goal_async(goal)
        rclpy.spin_until_future_complete(self, send_goal_future)

        goal_handle = send_goal_future.result()
        if not goal_handle.accepted:
            self.get_logger().error('❌ Gripper goal rejected')
            return

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        self.get_logger().info('🏁 Gripper motion finished')