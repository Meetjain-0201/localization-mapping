# Localization and Mapping Stack

**Phase 2** of the autonomous vehicle perception system - EKF sensor fusion and SLAM-based mapping.

**Author:** Meet Jain  
**Institution:** Northeastern University  

---

## Overview

This package builds upon the [sensor-fusion-stack](https://github.com/Meetjain-0201/sensor-fusion-stack) to provide:
- **EKF Localization**: Fuses IMU + wheel odometry for accurate pose estimation
- **2D SLAM**: Builds occupancy grid maps using SLAM Toolbox
- **LiDAR Processing**: Converts 3D point clouds to 2D laser scans

---

## Architecture
```
Gazebo Simulation
    ↓
3D LiDAR (/scan/points)  ←→  PointCloud→LaserScan  →  /scan (2D)
IMU (/imu/data)          ←→  EKF Filter             →  /odom/filtered
Wheel Odom (/odom)       ↗                          ↘  SLAM Toolbox  →  /map
```

---

## Prerequisites
```bash
# ROS2 Humble + dependencies from sensor-fusion-stack
sudo apt install -y \
  ros-humble-robot-localization \
  ros-humble-slam-toolbox \
  ros-humble-pointcloud-to-laserscan \
  ros-humble-nav2-map-server
```

---

## Installation
```bash
# Clone both repositories
cd ~/ros2_ws/src
git clone https://github.com/Meetjain-0201/sensor-fusion-stack.git
git clone https://github.com/Meetjain-0201/localization-mapping.git

# Build
cd ~/ros2_ws
colcon build
source install/setup.bash
```

---

## Usage

### Launch Full Stack (Simulation + Localization + SLAM)
```bash
ros2 launch localization_mapping mapping.launch.py
```

**Wait 15 seconds** for robot to spawn.

### Teleoperate Robot
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Drive around to build the map!

### Save Map
```bash
ros2 run nav2_map_server map_saver_cli -f ~/my_map
```

This saves `my_map.pgm` (image) and `my_map.yaml` (metadata).

---

## Visualization (Optional)
```bash
# Use custom RViz config
rviz2 -d ~/ros2_ws/install/localization_mapping/share/localization_mapping/rviz/mapping.rviz
```

**Note:** RViz may crash in WSL2 due to graphics limitations. Maps are still saved correctly.

---

## Configuration Files

| File | Purpose |
|------|---------|
| `config/ekf.yaml` | EKF sensor fusion parameters |
| `config/slam.yaml` | SLAM Toolbox settings |
| `config/pointcloud_to_laserscan.yaml` | 3D→2D conversion |
| `rviz/mapping.rviz` | RViz visualization config |

---

## Known Issues (WSL2)

1. **Gazebo crashes** after ~5-10 minutes (D3D12 bug) → Just restart
2. **RViz crashes** under load → Use map_saver_cli instead
3. **TF timing warnings** → Expected due to simulation timing drift

---

## Project Structure
```
localization_mapping/
├── config/
│   ├── ekf.yaml
│   ├── slam.yaml
│   └── pointcloud_to_laserscan.yaml
├── launch/
│   ├── mapping.launch.py
│   ├── localization.launch.py
│   └── slam.launch.py
├── rviz/
│   └── mapping.rviz
└── README.md
```

---

## Technical Details

### EKF Configuration
- **Sensors:** Wheel odometry (velocity) + IMU (orientation + acceleration)
- **Update rate:** 30 Hz
- **Frame tree:** `map → odom → base_footprint → base_link`

### SLAM Configuration
- **Algorithm:** SLAM Toolbox (Karto SLAM backend)
- **Resolution:** 0.05m (5cm per pixel)
- **Loop closure:** Enabled
- **Scan matcher:** Ceres solver with SCHUR_JACOBI preconditioner

---

## Future Work

- [ ] Add GPS integration to EKF
- [ ] Implement AMCL localization on saved maps
- [ ] Path planning with Nav2
- [ ] Dynamic obstacle avoidance

---

## License

MIT License

---

## Related Projects

- [Sensor Fusion Stack](https://github.com/Meetjain-0201/sensor-fusion-stack) (Phase 1)

---

**Last Updated:** January 14, 2026
