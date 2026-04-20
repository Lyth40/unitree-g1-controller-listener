#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from unitree_go.msg import WirelessController  # message from Unitree SDK
import sounddevice as sd
import soundfile as sf
import subprocess
import sys
import time

class WirelessListener(Node):
    def __init__(self):
        super().__init__('g1_controller')

        # Subscribe to the wireless controller topic
        self.subscription = self.create_subscription(
            WirelessController,
            '/wirelesscontroller',
            self.controller_callback,
            10
        )
        self.subscription  # prevent unused variable warning
        self.get_logger().info('✅ WirelessListener node started, listening to /wirelesscontroller')

    def controller_callback(self, msg: WirelessController):
        # Axes
        lx = msg.lx
        ly = msg.ly
        rx = msg.rx
        ry = msg.ry
        keys = msg.keys

        # Example: check if bit 5 is pressed (keys == 32 etc.)
        button5_pressed = bool(keys & (1 << 5))

        self.get_logger().info(
            f"keys={keys}"
        )

        
        if keys==160:
            binary = "/home/unitree/unitree_ros2/g1_take_picture"
            interface = "eth0"
            subprocess.run([binary, interface], stdout=sys.stdout, stderr=sys.stderr)
            print("done")
           
            

def main(args=None):
    rclpy.init(args=args)
    node = WirelessListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
