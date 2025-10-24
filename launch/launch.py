from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='mock_realsense_camera',
            executable='mock_rgb_publisher',
            parameters=[{
                'image_folder': 'data/rgb',
                'image_rate': 10.0,
            }],
        ),
        Node(
            package='mock_realsense_camera',
            executable='mock_depth_publisher',
            parameters=[{
                'image_folder': 'data/depth',
                'image_rate': 10.0,
            }],
        ),
        Node(
            package='mock_realsense_camera',
            executable='mock_camera_info_publisher',
            parameters=[{
                'camera_info_path': 'config/realsense_camera_info.yaml',
                'publish_rate': 10.0,
            }],
        ),
    ])
