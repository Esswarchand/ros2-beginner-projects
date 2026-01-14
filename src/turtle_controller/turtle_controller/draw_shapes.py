#!/usr/bin/env python3
"""
Draw shapes with TurtleSim
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
import math

class ShapeDrawer(Node):
    def __init__(self):
        super().__init__('shape_drawer')  # Node name required
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        self.get_logger().info("=== Shape Drawer ===")
        self.get_logger().info("Drawing a square...")
        
        # Draw a square
        self.draw_square()
        
        self.get_logger().info("Done!")
    
    def draw_square(self, size=2.0):
        """Draw a square with given side length"""
        for _ in range(4):
            # Move forward
            self.move_forward(size)
            # Turn 90 degrees
            self.turn_right(90)
    
    def move_forward(self, distance):
        """Move turtle forward by given distance"""
        speed = 1.0
        duration = distance / speed
        
        twist = Twist()
        twist.linear.x = speed
        
        start_time = time.time()
        while (time.time() - start_time) < duration:
            self.publisher.publish(twist)
            time.sleep(0.01)
        
        # Stop
        self.stop()
        time.sleep(0.5)
    
    def turn_right(self, angle_degrees):
        """Turn turtle right by given angle"""
        speed = 1.0
        # Convert degrees to radians for duration calculation
        duration = math.radians(angle_degrees) / speed
        
        twist = Twist()
        twist.angular.z = -speed  # Negative for right turn
        
        start_time = time.time()
        while (time.time() - start_time) < duration:
            self.publisher.publish(twist)
            time.sleep(0.01)
        
        # Stop
        self.stop()
        time.sleep(0.5)
    
    def stop(self):
        """Stop all movement"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.publisher.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = ShapeDrawer()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()