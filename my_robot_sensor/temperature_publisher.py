import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String
import random

class TemperaturePublisher(Node):
    def __init__(self):
        super().__init__('temperature_publisher')
        
        # Publisher for temperature data
        self.temp_publisher = self.create_publisher(
            Float32,
            'motor_temperature',
            10)
        
        # Publisher for alerts
        self.alert_publisher = self.create_publisher(
            String,
            'motor_alerts',
            10)
            
        self.timer = self.create_timer(1.0, self.publish_temperature)
        self.get_logger().info('🤖 Temperature Sensor Node Started!')

    def publish_temperature(self):
        # Publish temperature
        temp_msg = Float32()
        temp_msg.data = round(random.uniform(60.0, 120.0), 2)
        self.temp_publisher.publish(temp_msg)
        self.get_logger().info(f'Temperature: {temp_msg.data}°C')

        # Check threshold and publish alert
        alert_msg = String()
        if temp_msg.data > 100.0:
            alert_msg.data = f'⚠️ CRITICAL: Motor overheating at {temp_msg.data}°C — Maintenance required!'
            self.alert_publisher.publish(alert_msg)
            self.get_logger().warn(f'ALERT SENT: {alert_msg.data}')
        elif temp_msg.data > 85.0:
            alert_msg.data = f'⚡ WARNING: Temperature rising at {temp_msg.data}°C — Monitor closely!'
            self.alert_publisher.publish(alert_msg)
            self.get_logger().warn(f'WARNING SENT: {alert_msg.data}')
        else:
            self.get_logger().info('✅ Temperature normal')

def main(args=None):
    rclpy.init(args=args)
    node = TemperaturePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()