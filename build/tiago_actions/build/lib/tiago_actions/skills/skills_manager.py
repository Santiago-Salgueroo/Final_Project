import rclpy
from tiago_actions.moveit_pose_client import MoveItPoseClient
from tiago_actions.gripper_client import GripperClient
from tiago_actions.waypoint_controller import WaypointController

class SkillsManager:
    def __init__(self):
        self._inited = False
        self.moveit = None
        self.gripper = None
        self.waypoint = None

    def init(self):
        if self._inited:
            return
        rclpy.init()
        # crear clientes persistentes (nodos)
        self.moveit = MoveItPoseClient()
        self.gripper = GripperClient()
        # WaypointController es un nodo con timers; lo mantenemos vivo
        self.waypoint = WaypointController()
        self._inited = True

    def shutdown(self):
        if not self._inited:
            return
        # destruir nodos
        try:
            if self.waypoint is not None:
                self.waypoint.destroy_node()
        except Exception:
            pass
        try:
            if self.gripper is not None:
                self.gripper.destroy_node()
        except Exception:
            pass
        try:
            if self.moveit is not None:
                self.moveit.destroy_node()
        except Exception:
            pass
        rclpy.shutdown()
        self._inited = False
