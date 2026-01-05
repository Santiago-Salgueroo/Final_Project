import time

class PickSkill:
    def __init__(self, skills_manager, approach_height=0.12, retreat_height=0.20, settle_time=0.05):
        self.sm = skills_manager
        self.approach_h = approach_height
        self.retreat_h = retreat_height
        self.settle_time = settle_time

    def execute(self, x: float, y: float, z: float):
        ok = self.sm.moveit.move_and_wait(x, y, z + self.approach_h)
        if not ok:
            return False

        ok = self.sm.moveit.move_and_wait(x, y, z)
        if not ok:
            return False

        # cerrar gripper para agarrar
        self.sm.gripper.move_gripper(False)
        time.sleep(self.settle_time)

        ok = self.sm.moveit.move_and_wait(x, y, z + self.retreat_h)
        return ok


class PlaceSkill:
    def __init__(self, skills_manager, approach_height=0.12, retreat_height=0.20, settle_time=0.05):
        self.sm = skills_manager
        self.approach_h = approach_height
        self.retreat_h = retreat_height
        self.settle_time = settle_time

    def execute(self, x: float, y: float, z: float):
        ok = self.sm.moveit.move_and_wait(x, y, z + self.approach_h)
        if not ok:
            return False

        ok = self.sm.moveit.move_and_wait(x, y, z)
        if not ok:
            return False

        # abrir gripper para soltar
        self.sm.gripper.move_gripper(True)
        time.sleep(self.settle_time)

        ok = self.sm.moveit.move_and_wait(x, y, z + self.retreat_h)
        return ok
