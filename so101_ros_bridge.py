#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from lerobot.robots.so101_follower import SO101Follower, SO101FollowerConfig
import math


class SO101ROSBridge(Node):
    def __init__(self):
        super().__init__('so101_ros_bridge')

        # --- Initialize the physical SO-101 arm
        robot_cfg = SO101FollowerConfig(port="/dev/ttyACM0", id="so101")
        self.robot = SO101Follower(robot_cfg)
        self.robot.connect()

        # --- Subscribe to Isaac Sim's JointState topic
        self.create_subscription(JointState, '/so101/joint_targets', self.callback, 10)
        self.get_logger().info('SO-101 bridge ready, listening for /so101/joint_targets (JointState)')

    def callback(self, msg: JointState):
        """Receive joint angles from Isaac Sim (radians) and move the real arm."""
        joint_names = [
            'shoulder_pan.pos',
            'shoulder_lift.pos',
            'elbow_flex.pos',
            'wrist_flex.pos',
            'wrist_roll.pos',
            'gripper.pos'
        ]

        # Convert radians -> degrees for the LeRobot API
        positions_deg = [math.degrees(p) for p in msg.position[:6]]

        positions = dict(zip(joint_names, positions_deg))
        self.get_logger().info(f"Moving to: {positions}")
        self.robot.send_action(positions)   # or send_action() if your API prefers it


def main():
    rclpy.init()
    node = SO101ROSBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
