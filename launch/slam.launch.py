import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    pkg_share = get_package_share_directory('localization_mapping')
    slam_config = os.path.join(pkg_share, 'config', 'slam.yaml')
    pc_to_scan_config = os.path.join(pkg_share, 'config', 'pointcloud_to_laserscan.yaml')
    
    # PointCloud to LaserScan converter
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
        pc_to_scan_node,
        slam_node
    ])
