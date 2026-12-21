import time
import rclpy
from rclpy.action import ActionServer
from rclpy.executors import ExternalShutdownException, MultiThreadedExecutor
from rclpy.node import Node
from std_msgs.msg import String
from my_interfaces.action import CheckOrder
from my_interfaces.msg import OrderBoard


class Checker(Node):
    def __init__(self):
        super().__init__('checker')
        self.order = []
        self.left = []
        self.wrong = 0
        self.declare_parameter('max_wrong', 2)
        self.status = 'waiting'
        self.create_subscription(
            String, 'scanned_item', self.on_scan, 10)
        self.pub = self.create_publisher(
            OrderBoard, 'order_board', 10)
        ActionServer(self, CheckOrder, 'check_order', self.on_goal)

    def on_scan(self, msg):
        if self.status != 'checking':
            return
        item = msg.data
        if item in self.left:
            self.left.remove(item)
            self.get_logger().info(f'채움: {item}')
        else:
            self.wrong += 1
            self.last_wrong = item
            self.get_logger().info(f'틀림 {self.wrong}: {item}')
            if self.wrong > self.max_wrong:
                self.status = 'aborted'
                self.get_logger().info('중단: 사람을 부릅니다')
        if not self.left:
            self.status = 'complete'
            self.get_logger().info('완료')
        self.publish_board()

    def on_goal(self, goal_handle):
        self.order = goal_handle.request.order.split()
        self.left = list(self.order)
        self.wrong = 0
        self.last_wrong = ''
        self.status = 'checking'
        self.max_wrong = self.get_parameter('max_wrong').value
        if not self.left:
            self.status = 'aborted'
            self.publish_board()
            goal_handle.abort()
            return CheckOrder.Result()
        self.publish_board()
        feedback = CheckOrder.Feedback()
        feedback.total = len(self.order)
        while self.left:
            if self.status == 'aborted':
                goal_handle.abort()
                result = CheckOrder.Result()
                result.complete = False
                result.wrong = self.wrong
                return result
            time.sleep(0.5)
            feedback.filled = len(self.order) - len(self.left)
            goal_handle.publish_feedback(feedback)
        goal_handle.succeed()
        result = CheckOrder.Result()
        result.complete = True
        result.wrong = self.wrong
        return result

    def board(self):
        done = len(self.order) - len(self.left)
        rest = ' '.join(self.left)
        text = f'진행: {done}/{len(self.order)} 남은 것: {rest}'
        if self.status == 'aborted':
            text += f' 마지막 틀림: {self.last_wrong}'
        return text

    def publish_board(self):
        msg = OrderBoard()
        msg.board = self.board()
        msg.wrong_left = max(0, self.max_wrong - self.wrong)
        msg.status = self.status
        self.pub.publish(msg)
        self.get_logger().info(msg.board)


def main():
    rclpy.init()
    node = Checker()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        rclpy.try_shutdown()
