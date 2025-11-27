import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import roslibpy

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        self.client = roslibpy.Ros(host='172.19.160.132', port=9090)
        self.client.run()

        self.subscriber = roslibpy.Topic(self.client, '/turtle_action', 'std_msgs/String')
        self.subscriber.subscribe(self.action_callback)

    def action_callback(self, message):
        action = message['data']
        twist = Twist()

        if action == "go_forward":
            twist.linear.x = 2.0
            twist.angular.z = 0.0
        elif action == "turn_left":
            twist.linear.x = 0.0
            twist.angular.z = 1.5
        elif action == "turn_right":
            twist.linear.x = 0.0
            twist.angular.z = -1.5

        self.publisher.publish(twist)
        self.get_logger().info(f"Turtle action: {action}")

def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()