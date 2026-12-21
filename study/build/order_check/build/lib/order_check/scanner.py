import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
from my_interfaces.msg import OrderBoard


class Scanner(Node):
    def __init__(self):
        super().__init__('scanner')
        self.pub = self.create_publisher(
            String, 'scanned_item', 10)
        self.create_subscription(
            OrderBoard, 'order_board', self.on_board, 10)

    def on_board(self, msg):
        print(f'{msg.board} | 남은 허용: {msg.wrong_left} '
              f'| {msg.status}')


def main():
    rclpy.init()
    node = Scanner()
    try:
        while rclpy.ok():
            msg = String()
            msg.data = input('품목: ')
            node.pub.publish(msg)
            rclpy.spin_once(node, timeout_sec=1.0)
    except (KeyboardInterrupt, EOFError, ExternalShutdownException):
        pass
    finally:
        rclpy.try_shutdown()
