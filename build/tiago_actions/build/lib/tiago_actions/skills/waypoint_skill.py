class WaypointSkill:
    def __init__(self, skills_manager):
        self.sm = skills_manager

    def execute(self, waypoints, timeout=None):
        """
        waypoints: lista de tuplas [(x,y), ...] en odom frame
        timeout: segundos para esperar (None = sin timeout)
        """
        # establecer waypoints en el nodo y esperar su finalización
        self.sm.waypoint.set_waypoints(waypoints)
        ok = self.sm.waypoint.wait_until_finished(timeout=timeout)
        return ok
