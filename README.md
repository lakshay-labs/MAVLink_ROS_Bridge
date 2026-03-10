# MAVLink-to-ROS Communication Bridge

**Goal:** Bridge the gap between low-level flight control (Ardupilot/MAVLink) and high-level robotic autonomy (ROS) for defensive drone/rover operations.

---

## Key Bridge Features
*   **Telemetry Streaming:** Extracts IMU, GPS, and Battery data from MAVLink and publishes them as **ROS Topics**.
*   **Command Passthrough:** Translates high-level ROS commands (`geometry_msgs/PoseStamped`) into MAVLink packets (`SET_POSITION_TARGET_GLOBAL_INT`).
*   **Async Processing:** Uses Python threading to ensure zero-latency message parsing at 50Hz.
*   **Safety Watchdog:** Automatically triggers a ROS-side "Emergency Landing" state if MAVLink heartbeats are interrupted.

---

## Technical Stack
*   **Framework:** ROS (Noetic/Humble) or ROS 2
*   **Protocol:** MAVLink 2.0
*   **Library:** `pymavlink` (MAVLink side) + `rospy`/`rclpy` (ROS side)
*   **Platform:** Compatible with Jetson Nano, Raspberry Pi, or any Ubuntu-based Companion Computer.

---

## Project Structure
*   `scripts/`: Python source code for the bridge node.
*   `msg/`: Custom ROS message definitions (if needed).
*   `launch/`: YAML configuration and `.launch` files for one-click startup.

---

## How to Reproduce
1. Install dependencies: `pip install pymavlink rospy`
2. Connect your hardware (or SITL simulator).
3. Start the bridge: `python scripts/bridge_node.py --connection udp:127.0.0.1:14550`
