#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from moveit_commander import MoveGroupCommander, RobotCommander

class MoveItJointTest(Node):

    def __init__(self):
        super().__init__('moveit_joint_test')

        robot = RobotCommander()
        group = MoveGroupCommander("arm_torso")

        self.get_logger().info("Current joint values:")
        self.get_logger().info(str(group.get_current_joint_values()))

        # Target seguro (similar a home)
        joint_goal = group.get_current_joint_values()
        joint_goal[0] = 0.25   # torso
        joint_goal[1] = 0.20
        joint_goal[2] = -1.2
        joint_goal[3] = -0.3
        joint_goal[4] = 1.5
        joint_goal[5] = -1.57
        joint_goal[6] = 1.3
        joint_goal[7] = 0.0

        group.go(joint_goal, wait=True)
        group.stop()

        self.get_logger().info("Motion completed")

def main():
    rclpy.init()
    node = MoveItJointTest()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
