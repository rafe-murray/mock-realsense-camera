import yaml
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo

class MockCameraInfoPublisher(Node):
    def __init__(self):
        super().__init__('mock_camera_info_publisher')
        self.declare_parameter('camera_info_path', 'config/realsense_camera_info.yaml')
        self.declare_parameter('publish_rate', 10.0)

        path = self.get_parameter('camera_info_path').get_parameter_value().string_value
        rate = self.get_parameter('publish_rate').get_parameter_value().double_value

        with open(path, 'r') as f:
            cam_info_dict = yaml.safe_load(f)

        self.rgb_info = CameraInfo()
        self.rgb_info.header.frame_id = 'camera_color_optical_frame'
        self.depth_info = CameraInfo()
        self.depth_info.header.frame_id = 'camera_depth_optical_frame'

        for key, val in cam_info_dict.items():
            if hasattr(self.rgb_info, key):
                setattr(self.rgb_info, key, val)
                setattr(self.depth_info, key, val)

        self.rgb_pub = self.create_publisher(CameraInfo, '/camera/color/camera_info', 10)
        self.depth_pub = self.create_publisher(CameraInfo, '/camera/depth/camera_info', 10)
        self.timer = self.create_timer(1.0 / rate, self.publish_info)

    def publish_info(self):
        now = self.get_clock().now().to_msg()
        self.rgb_info.header.stamp = now
        self.depth_info.header.stamp = now
        self.rgb_pub.publish(self.rgb_info)
        self.depth_pub.publish(self.depth_info)
