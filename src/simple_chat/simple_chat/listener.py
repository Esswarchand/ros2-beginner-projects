#!/user/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Listener(Node):
    def __init__(self):
        super().__init__('listener')

        self.create_subscription(String, 'chat', self.callback, 10)

        self.get_logger().info('Listener node started, waiting for messages...')

    def callback(self, msg):
        self.get_logger().info(f'i heard "{msg.data}"')


def main(args=None):
    rclpy.init(args=args)
    listener_node = Listener()

    try:
        rclpy.spin(listener_node)
    except KeyboardInterrupt:
        pass
    finally:
        listener_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()