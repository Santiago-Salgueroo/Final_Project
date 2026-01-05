# example_mcp.py
from tiago_actions.skills.skills_manager import SkillsManager
from tiago_actions.skills.basic_skills import GoToSkill, GripperSkill
from tiago_actions.skills.pick_place_skills import PickSkill, PlaceSkill
from tiago_actions.skills.waypoint_skill import WaypointSkill

def main():
    sm = SkillsManager()
    sm.init()

    # crear skills
    goto = GoToSkill(sm)
    grip = GripperSkill(sm)
    pick = PickSkill(sm)
    place = PlaceSkill(sm)
    waypoints = WaypointSkill(sm)

    # usar waypoints
    wp_list = [(1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    ok = waypoints.execute(wp_list, timeout=120.0)
    print("Waypoints finished:", ok)

    # pick and place
    pick_ok = pick.execute(0.6, 0.0, 0.75)
    print("Pick:", pick_ok)

    place_ok = place.execute(0.3, 0.6, 0.75)
    print("Place:", place_ok)

    wp_list = [(2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]
    ok = waypoints.execute(wp_list, timeout=120.0)
    print("Waypoints2 finished:", ok)

    sm.shutdown()

if __name__ == '__main__':
    main()