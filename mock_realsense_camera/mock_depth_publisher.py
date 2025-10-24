import os
import cv2
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

class MockDepthPublisher(Node):
    def __init__(self):
        super().__init__('mock_depth_publisher')
        self.declare_parameter('image_folder', 'data/depth')
        self.declare_parameter('image_rate', 10.0)

        self.image_folder = self.get_parameter('image_folder').get_parameter_value().string_value
        self.image_rate = self.get_parameter('image_rate').get_parameter_value().double_value

        self.publisher = self.create_publisher(Image, '/camera/depth/image_raw', 10)
        self.bridge = CvBridge()

        self.images = sorted([f for f in os.listdir(self.image_folder) if f.endswith('.png')])
        self.index = 0

        self.timer = self.create_timer(1.0 / self.image_rate, self.publish_image)
        self.get_logger().info(f'Loaded {len(self.images)} depth images from {self.image_folder}')

    def publish_image(self):
        if not self.images:
            self.get_logger().warn('No depth images found!')
            return

        img_path = os.path.join(self.image_folder, self.images[self.index])
        depth = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
        # assume 16-bit depth PNGs
        msg = self.bridge.cv2_to_imgmsg(depth, encoding='16UC1')
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_depth_optical_frame'
        self.publisher.publish(msg)

        self.index = (self.index + 1) % len(self.images)
