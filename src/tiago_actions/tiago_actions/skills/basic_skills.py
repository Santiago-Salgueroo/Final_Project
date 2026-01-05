class GoToSkill:
    def __init__(self, skills_manager):
        self.sm = skills_manager

    def execute(self, x: float, y: float, z: float):
        return self.sm.moveit.move_and_wait(x, y, z)


class GripperSkill:
    def __init__(self, skills_manager):
        self.sm = skills_manager

    def open(self):
        return self.sm.gripper.move_gripper(True)

    def close(self):
        return self.sm.gripper.move_gripper(False)
