import sys
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from moveit_msgs.action import MoveGroup
from moveit_msgs.msg import Constraints, PositionConstraint, OrientationConstraint
from geometry_msgs.msg import PoseStamped
from shape_msgs.msg import SolidPrimitive


class MoveItPoseClient(Node):

    def __init__(self):
        super().__init__('moveit_pose_client')

        self.client = ActionClient(self, MoveGroup, '/move_action')
        self.get_logger().info('⏳ Waiting for MoveIt...')
        self.client.wait_for_server()
        self.get_logger().info('✅ Connected to MoveIt')

    def send_goal(self, x: float, y: float, z: float):
        goal = MoveGroup.Goal()
        req = goal.request

        # -----------------------------
        # Planning parameters
        # -----------------------------
        req.group_name = 'arm_torso'
        req.allowed_planning_time = 10.0
        req.max_velocity_scaling_factor = 0.2
        req.max_acceleration_scaling_factor = 0.2

        # -----------------------------
        # Target pose
        # -----------------------------
        target = PoseStamped()
        target.header.frame_id = 'base_footprint'
        target.pose.position.x = float(x)
        target.pose.position.y = float(y)
        target.pose.position.z = float(z)
        target.pose.orientation.w = 1.0  # orientación neutra válida

        # -----------------------------
        # Position constraint
        # -----------------------------
        pc = PositionConstraint()
        pc.header = target.header
        pc.link_name = 'gripper_link'

        box = SolidPrimitive()
        box.type = SolidPrimitive.BOX
        box.dimensions = [0.03, 0.03, 0.03]

        pc.constraint_region.primitives.append(box)
        pc.constraint_region.primitive_poses.append(target.pose)
        pc.weight = 1.0

        # -----------------------------
        # Orientation constraint
        # -----------------------------
        oc = OrientationConstraint()
        oc.header = target.header
        oc.link_name = 'gripper_link'
        oc.orientation = target.pose.orientation
        oc.absolute_x_axis_tolerance = 0.1
        oc.absolute_y_axis_tolerance = 0.1
        oc.absolute_z_axis_tolerance = 0.1
        oc.weight = 1.0

        constraints = Constraints()
        constraints.position_constraints.append(pc)
        constraints.orientation_constraints.append(oc)

        req.goal_constraints.clear()
        req.goal_constraints.append(constraints)

        # -----------------------------
        # Send goal
        # -----------------------------
        self.get_logger().info('📤 Sending pose goal...')
        self._goal_future = self.client.send_goal_async(goal)
        self._goal_future.add_done_callback(self._goal_response_cb)

    def _goal_response_cb(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error('❌ Goal rejected')
            self._result_future = None
            return

        self.get_logger().info('✅ Goal accepted')
        self._result_future = goal_handle.get_result_async()

    # --------------------------------------------------
    # Helper: blocking call for skills (pick/place)
    # --------------------------------------------------
    def move_and_wait(self, x: float, y: float, z: float):
        self.send_goal(x, y, z)

        # 1️⃣ Esperar respuesta del goal
        rclpy.spin_until_future_complete(self, self._goal_future)
        goal_handle = self._goal_future.result()

        if not goal_handle.accepted:
            self.get_logger().error('❌ Goal rejected')
            return False

        self.get_logger().info('🎯 Goal accepted, waiting for result')

        # 2️⃣ Esperar resultado de MoveIt
        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)

        self.get_logger().info('🏁 Motion finished')
        return True


# ======================================================
# Standalone execution (ros2 run)
# ======================================================
def main():
    rclpy.init()

    if len(sys.argv) != 4:
        print("Usage: ros2 run tiago_actions moveit_pose_client_controller x y z")
        return

    x, y, z = map(float, sys.argv[1:4])

    node = MoveItPoseClient()
    node.move_and_wait(x, y, z)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
