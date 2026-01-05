import sys
import subprocess

def run(cmd):
    subprocess.run(cmd, shell=True, check=True)

def pick_simple(x, y, z):
    print("🟡 PRE-GRASP")
    run(f"ros2 run tiago_actions moveit_pose_client --x {x} --y {y} --z {z+0.10}")

    print("🟡 OPEN GRIPPER")
    run("ros2 run tiago_actions gripper_client")

    print("🟡 GRASP")
    run(f"ros2 run tiago_actions moveit_pose_client --x {x} --y {y} --z {z}")

    print("🟡 CLOSE GRIPPER")
    run("ros2 run tiago_actions gripper_client")

    print("🟡 LIFT")
    run(f"ros2 run tiago_actions moveit_pose_client --x {x} --y {y} --z {z+0.20}")

def main():
    if len(sys.argv) != 4:
        print("Usage: pick_simple_controller x y z")
        return

    x = float(sys.argv[1])
    y = float(sys.argv[2])
    z = float(sys.argv[3])

    pick_simple(x, y, z)

if __name__ == "__main__":
    main()
