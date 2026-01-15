import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    # Package directories
    sensor_fusion_pkg = get_package_share_directory('sensor_fusion_stack')
    localization_pkg = get_package_share_directory('localization_mapping')
    
    # Config files
    ekf_config = os.path.join(localization_pkg, 'config', 'ekf.yaml')
    slam_config = os.path.join(localization_pkg, 'config', 'slam.yaml')
    pc_to_scan_config = os.path.join(localization_pkg, 'config', 'pointcloud_to_laserscan.yaml')
    
    # ========== Phase 1: Simulation ==========
    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            os.path.join(sensor_fusion_pkg, 'launch', 'simulation.launch.py')
        ])
    )
    
    # ========== Phase 2: Localization & Mapping ==========
    
    # EKF Localization
    ekf_node = Node(
        package='robot_localization',
        executable='ekf_node',
        name='ekf_filter_node',
        output='screen',
        parameters=[ekf_config]
    )
    
    # PointCloud to LaserScan
    pc_to_scan_node = Node(
        package='pointcloud_to_laserscan',
        executable='pointcloud_to_laserscan_node',
        name='pointcloud_to_laserscan',
        parameters=[pc_to_scan_config],
        remappings=[
            ('cloud_in', '/scan/points'),
            ('scan', '/scan')
        ]
    )
    
    # SLAM Toolbox
    slam_node = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[slam_config]
    )
    
    return LaunchDescription([
        simulation,
        ekf_node,
        pc_to_scan_node,
        slam_node
    ])
