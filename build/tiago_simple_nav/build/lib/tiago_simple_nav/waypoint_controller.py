#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import math


class WaypointController(Node):

    def __init__(self):
        super().__init__('waypoint_controller')

        # ===== LISTA DE WAYPOINTS (odom frame) =====
        self.waypoints = [
            (2.0, 0.0),
            (4.0, 4.0),
            (2.0, 2.0),
            (0.0, 0.0)
        ]

        self.current_wp = 0

        self.x = 0.0
        self.y = 0.0
        self.yaw = 0.0

        self.cmd_pub = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.odom_sub = self.create_subscription(
            Odometry,
            '/mobile_base_controller/odom',
            self.odom_callback,
            10
        )

        self.timer = self.create_timer(0.1, self.control_loop)

        self.get_logger().info("Waypoint controller started")

    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y

        q = msg.pose.pose.orientation
        siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1.0 - 2.0 * (q.y*q.y + q.z*q.z)
        self.yaw = math.atan2(siny_cosp, cosy_cosp)

    def control_loop(self):

        if self.current_wp >= len(self.waypoints):
            self.stop_robot()
            self.get_logger().info("✅ All waypoints reached")
            self.timer.cancel()
            return

        goal_x, goal_y = self.waypoints[self.current_wp]

        dx = goal_x - self.x
        dy = goal_y - self.y

        distance = math.sqrt(dx*dx + dy*dy)
        angle_to_goal = math.atan2(dy, dx)
        angle_error = math.atan2(
            math.sin(angle_to_goal - self.yaw),
            math.cos(angle_to_goal - self.yaw)
        )

        cmd = Twist()

        if distance > 0.08:
            cmd.linear.x = min(0.35, distance)
            cmd.angular.z = 1.5 * angle_error
        else:
            self.get_logger().info(
                f"🎯 Waypoint {self.current_wp} reached"
            )
            self.current_wp += 1
            cmd.linear.x = 0.0
            cmd.angular.z = 0.0

        self.cmd_pub.publish(cmd)

    def stop_robot(self):
        cmd = Twist()
        self.cmd_pub.publish(cmd)


def main():
    rclpy.init()
    node = WaypointController()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
