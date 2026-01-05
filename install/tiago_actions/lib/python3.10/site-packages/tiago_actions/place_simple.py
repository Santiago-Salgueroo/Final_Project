import sys
import rclpy
import time
from tiago_actions.moveit_pose_client import MoveItPoseClient
from tiago_actions.gripper_client import GripperClient


def place_simple(x, y, z):
    rclpy.init()

    moveit = MoveItPoseClient()
    gripper = GripperClient()

    print("🟢 PRE-PLACE")
    moveit.move_and_wait(x, y, z + 0.12)

    print("🟢 DESCEND")
    moveit.move_and_wait(x, y, z)

    print("🟢 OPEN GRIPPER")
    gripper.move_gripper(True)

    print("⏳ Waiting before retreat")
    time.sleep(0.1)

    print("🟢 CLOSE GRIPPER")
    gripper.move_gripper(False)

    print("🟢 RETREAT")
    moveit.move_and_wait(x, y, z + 0.20)

    gripper.destroy_node()
    moveit.destroy_node()
    rclpy.shutdown()


def main():
    x, y, z = map(float, sys.argv[1:4])
    place_simple(x, y, z)
