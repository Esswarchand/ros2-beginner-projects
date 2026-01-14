#!/user/bin/env python3

"""
Simple ROS 2 Talker Node
Publishes messages to the 'chat' topic every second
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time

class Talker(Node):
    def __init__(self):
        super().__init__('talker')

        self.publisher = self.create_publisher(String, 'chat', 10)

        timer_period = 1.0
        self.timer = self.create_timer(timer_period, self.timer_callback)

        self.count = 0
        self.get_logger().info('talker node started!, publishing messages')

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello MetalMental: {self.count}'

        self.publisher.publish(msg)

        self.get_logger().info(f'Publishing: {msg.data}')

        self.count += 1

def main(args=None):
    rclpy.init()

    talker_node = Talker()

    try:
        rclpy.spin(talker_node)
    except KeyboardInterrupt:
        pass
    finally:
        talker_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

