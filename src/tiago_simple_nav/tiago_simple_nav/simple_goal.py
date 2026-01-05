import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import math


class SimpleGoalController(Node):

    def __init__(self):
        super().__init__('simple_goal_controller')

        # Objetivo (metros)
        self.goal_x = 2.0
        self.goal_y = 2.0

        self.x = 0.0
        self.y = 0.0
        self.yaw = 0.0

        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.odom_sub = self.create_subscription(
            Odometry,
            '/mobile_base_controller/odom',
            self.odom_callback,
            10
        )

        self.timer = self.create_timer(0.1, self.control_loop)

        self.get_logger().info("TIAGo simple goal controller started")

    def odom_callback(self, msg):
        self.x = msg.pose.pose.position.x
        self.y = msg.pose.pose.position.y

        q = msg.pose.pose.orientation
        siny_cosp = 2.0 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1.0 - 2.0 * (q.y * q.y + q.z * q.z)
        self.yaw = math.atan2(siny_cosp, cosy_cosp)

    def control_loop(self):
        dx = self.goal_x - self.x
        dy = self.goal_y - self.y

        distance = math.sqrt(dx**2 + dy**2)
        angle_to_goal = math.atan2(dy, dx)
        angle_error = angle_to_goal - self.yaw

        angle_error = math.atan2(
            math.sin(angle_error),
            math.cos(angle_error)
        )

        cmd = Twist()

        if distance > 0.05:
            cmd.linear.x = min(0.4, distance)
            cmd.angular.z = 1.8 * angle_error
        else:
            cmd.linear.x = 0.0
            cmd.angular.z = 0.0
            self.get_logger().info("🎯 Goal reached")
            self.timer.cancel()

        self.cmd_pub.publish(cmd)


def main():
    rclpy.init() # Inicia comunicacion con ROS2
    node = SimpleGoalController() # Crea el nodo
    rclpy.spin(node) # Mantiene el nodo activo hasta que se cierre
    rclpy.shutdown() # Cierra la comunicacion con ROS2


if __name__ == '__main__':
    main()
