import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16
#変更: ここにあったrclpy.init()、node = ...、pub = ...、n = 0の4行は消す

class Listener(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("listener") #Nodeのオブジェクトとしての初期化
        self.sub = self.create_subscription(Int16, "countup",self.cb, 10)

    def cb(self, msg):
        self.get_logger().info("Listen: %d" % msg.data)             #変更: コールバックをメソッドに（classの中に書く）#変更: global nは不要


def main():
    rclpy.init()              #変更: ここで初期化
    node = Listener()           #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)          #あとは__init__が呼ばれてすべてが動き出す

