#!/usr/bin/env python3
"""
TurtleSim Keyboard Controller - SIMPLE WORKING VERSION
Use WASD to control the turtle
"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys
import tty
import termios

class TurtleTeleop(Node):
    def __init__(self):
        # FIX: Always provide node name as first argument
        super().__init__('turtle_teleop')
        
        # Create publisher
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        
        # Print instructions
        self.get_logger().info("=== TurtleSim Keyboard Controller ===")
        self.get_logger().info("Controls: W=Forward, S=Backward, A=Left, D=Right")
        self.get_logger().info("          Space=Stop, Q=Quit")
        self.get_logger().info("Press keys to control turtle...")
        
        # Start control loop
        self.control_loop()
    
    def get_single_key(self):
        """Get a single key press without waiting for Enter"""
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            key = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return key
    
    def control_loop(self):
        """Main control loop"""
        while rclpy.ok():
            # Get key press
            key = self.get_single_key().lower()
            
            # Create twist message
            twist = Twist()
            
            # Handle key presses
            if key == 'q':
                self.get_logger().info("Quitting...")
                break
            elif key == 'w':
                twist.linear.x = 2.0
                self.get_logger().info("FORWARD")
            elif key == 's':
                twist.linear.x = -2.0
                self.get_logger().info("BACKWARD")
            elif key == 'a':
                twist.angular.z = 2.0
                self.get_logger().info("TURN LEFT")
            elif key == 'd':
                twist.angular.z = -2.0
                self.get_logger().info("TURN RIGHT")
            elif key == ' ':
                twist.linear.x = 0.0
                twist.angular.z = 0.0
                self.get_logger().info("STOP")
            else:
                # Ignore other keys
                continue
            
            # Publish the command
            self.publisher.publish(twist)
    
    def stop_turtle(self):
        """Ensure turtle stops when exiting"""
        twist = Twist()
        twist.linear.x = 0.0
        twist.angular.z = 0.0
        self.publisher.publish(twist)

def main(args=None):
    # Initialize ROS 2
    rclpy.init(args=args)
    
    # Create node
    node = TurtleTeleop()
    
    # Stop turtle before exiting
    node.stop_turtle()
    
    # Cleanup
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()