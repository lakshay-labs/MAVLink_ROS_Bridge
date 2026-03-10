import rospy
from pymavlink import mavutil
import time
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String

"""
MAVLink-to-ROS Communication Bridge Prototype
Bridges the gap between Ardupilot (MAVLink) and ROS.
"""

class MAVLinkROSBridge:
    def __init__(self, connection_string):
        # 1. Initialize ROS Node
        rospy.init_node('mavlink_ros_bridge', anonymous=True)
        self.pub = rospy.Publisher('/mavlink/telemetry', String, queue_size=10)
        
        # 2. Connect to MAVLink (SITL or Real)
        print(f"Connecting to MAVLink on {connection_string}...")
        self.master = mavutil.mavlink_connection(connection_string)
        self.master.wait_heartbeat()
        print("MAVLink Heartbeat Received!")

    def run(self):
        """ Main Loop: Listen for MAVLink messages and publish to ROS """
        while not rospy.is_shutdown():
            msg = self.master.recv_match(blocking=True)
            if not msg:
                continue
            
            # 3. Example: Listen for 'ATTITUDE' telemetry
            if msg.get_type() == 'ATTITUDE':
                telem_str = f"Roll: {msg.roll}, Pitch: {msg.pitch}, Yaw: {msg.yaw}"
                rospy.loginfo(telem_str)
                self.pub.publish(telem_str)
            
            # 4. Example: Listen for 'SYS_STATUS' (Battery)
            if msg.get_type() == 'SYS_STATUS':
                battery_info = f"Battery Voltage: {msg.voltage_battery / 1000.0}V"
                self.pub.publish(battery_info)

if __name__ == '__main__':
    # Default: UDP connection to SITL simulator
    bridge = MAVLinkROSBridge('udp:127.0.0.1:14550')
    try:
        bridge.run()
    except rospy.ROSInterruptException:
        pass
