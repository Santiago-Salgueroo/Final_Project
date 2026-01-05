import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from moveit_msgs.action import MoveGroup
from moveit_msgs.msg import (
    MotionPlanRequest,
    Constraints,
    PositionConstraint,
    OrientationConstraint
)

from geometry_msgs.msg import PoseStamped
from shape_msgs.msg import SolidPrimitive


class MoveItCartesianClient(Node):

    def __init__(self):
        super().__init__('moveit_cartesian_client')

        self.client = ActionClient(self, MoveGroup, '/move_action')
        self.get_logger().info('⏳ Waiting for MoveIt action server...')
        self.client.wait_for_server()
        self.get_logger().info('✅ Connected to /move_action')

        self.send_goal()

    def send_goal(self):
        goal = MoveGroup.Goal()
        req = MotionPlanRequest()

        # 🔹 Planning group
        req.group_name = 'arm_torso'

        # 🔹 Planning parameters
        req.allowed_planning_time = 5.0
        req.num_planning_attempts = 5
        req.max_velocity_scaling_factor = 0.2
        req.max_acceleration_scaling_factor = 0.2

        # =========================
        # 📍 Target Pose
        # =========================
        target = PoseStamped()
        target.header.frame_id = 'base_footprint'
        target.pose.position.x = 0.6
        target.pose.position.y = 0.0
        target.pose.position.z = 0.9

        target.pose.orientation.x = 0.0
        target.pose.orientation.y = 0.0
        target.pose.orientation.z = 0.0
        target.pose.orientation.w = 1.0

        # =========================
        # 📦 Position Constraint
        # =========================
        pos = PositionConstraint()
        pos.header.frame_id = target.header.frame_id
        pos.link_name = 'gripper_link'

        box = SolidPrimitive()
        box.type = SolidPrimitive.BOX
        box.dimensions = [0.02, 0.02, 0.02]

        pos.constraint_region.primitives.append(box)
        pos.constraint_region.primitive_poses.append(target.pose)
        pos.weight = 1.0

        # =========================
        # 🧭 Orientation Constraint
        # =========================
        ori = OrientationConstraint()
        ori.header.frame_id = target.header.frame_id
        ori.link_name = 'gripper_link'
        ori.orientation = target.pose.orientation
        ori.absolute_x_axis_tolerance = 0.1
        ori.absolute_y_axis_tolerance = 0.1
        ori.absolute_z_axis_tolerance = 0.1
        ori.weight = 1.0

        constraints = Constraints()
        constraints.position_constraints.append(pos)
        constraints.orientation_constraints.append(ori)

        req.goal_constraints.append(constraints)
        goal.request = req

        self.get_logger().info('📤 Sending Cartesian goal...')
        send_future = self.client.send_goal_async(goal)
        send_future.add_done_callback(self.goal_response_cb)

    def goal_response_cb(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('❌ Goal rejected')
            return

        self.get_logger().info('✅ Goal accepted')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_cb)

    def result_cb(self, future):
        result = future.result().result
        self.get_logger().info(f'🏁 Finished with error code: {result.error_code.val}')
        rclpy.shutdown()


def main():
    rclpy.init()
    node = MoveItCartesianClient()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
