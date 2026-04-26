import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class RobotArmController(Node):
    def __init__(self):
        super().__init__('robot_arm_controller')
        
        # Publisher to joint trajectory controller
        self.publisher = self.create_publisher(
            JointTrajectory,
            '/panda_arm_controller/joint_trajectory',
            10)
        
        self.joint_names = [
            'panda_joint1',
            'panda_joint2', 
            'panda_joint3',
            'panda_joint4',
            'panda_joint5',
            'panda_joint6',
            'panda_joint7'
        ]
        
        # Wait 3 seconds then start sequence
        self.timer = self.create_timer(3.0, self.run_sequence)
        self.step = 0
        
        # Define pick and place positions
        self.sequence = [
            {
                'name': 'HOME',
                'joints': [0.0, -0.785, 0.0, -2.356, 0.0, 1.571, 0.785],
                'time': 3
            },
            {
                'name': 'PICK',
                'joints': [0.5, -0.5, 0.5, -2.0, 0.0, 1.8, 0.785],
                'time': 3
            },
            {
                'name': 'PLACE',
                'joints': [-0.5, -0.5, 0.5, -2.0, 0.0, 1.8, 0.785],
                'time': 3
            },
            {
                'name': 'HOME',
                'joints': [0.0, -0.785, 0.0, -2.356, 0.0, 1.571, 0.785],
                'time': 3
            }
        ]
        
        self.get_logger().info('🤖 Robot Arm Controller Ready!')
        self.get_logger().info('Starting Pick and Place sequence in 3 seconds...')

    def run_sequence(self):
        if self.step >= len(self.sequence):
            self.get_logger().info('✅ Pick and Place Complete!')
            self.timer.cancel()
            return
        
        pos = self.sequence[self.step]
        self.move_to(pos['name'], pos['joints'], pos['time'])
        self.step += 1

    def move_to(self, name, joint_positions, seconds):
        msg = JointTrajectory()
        msg.joint_names = self.joint_names
        
        point = JointTrajectoryPoint()
        point.positions = joint_positions
        point.velocities = [0.0] * 7
        point.time_from_start = Duration(sec=seconds)
        
        msg.points = [point]
        self.publisher.publish(msg)
        
        self.get_logger().info(
            f'➡️  Moving to {name} position...'
        )
        self.get_logger().info(
            f'   Joints: {[round(j,2) for j in joint_positions]}'
        )

def main(args=None):
    rclpy.init(args=args)
    node = RobotArmController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()