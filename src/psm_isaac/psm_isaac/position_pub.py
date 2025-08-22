import time
import rclpy
from rclpy.node import Node
import numpy as np
from sensor_msgs.msg import JointState
from psm_isaac.dvrkKinematics import dvrkKinematics
import random
from needlepose_msg.msg import NeedlePose


def inverse_kinematics(x, y, z):
    return dvrkKinematics.pose_to_joint(pos=[x, y, z], rot=[0, 0, 0, 1])


class position_pub(Node):
    def __init__(self):
        super().__init__('position_pub')

        # publishers
        self.pub_L = self.create_publisher(JointState, '/PSM_L/joint_commands', 10)
        self.pub_R = self.create_publisher(JointState, '/PSM_R/joint_commands', 10)

        self.needle_sub = self.create_subscription(NeedlePose, "needle_pose", self.move_robot, 10)

        # joint state template
        self.names = [
            "psm_yaw_joint",
            "psm_pitch_end_joint",
            "psm_main_insertion_joint",
            "psm_tool_roll_joint",
            "psm_tool_pitch_joint",
            "psm_tool_yaw_joint",
            "psm_tool_gripper1_joint",
            "psm_tool_gripper2_joint",
        ]

        # base offsets
        self.base_L = (0.15, 0.0, 0.38)
        self.base_R = (-0.15, 0.0, 0.38)

        #self.timer = self.create_timer(0.1, self.timer_callback)
    
    def move_robot(self, msg):
        now = self.get_clock().now().to_msg()
        needle_transform = msg.matrix
        x, y, z = needle_transform[3], needle_transform[7], needle_transform[11]

        xL, yL, zL = (x - self.base_L[0], y - self.base_L[1], z - self.base_L[2])
        xR, yR, zR = (x - self.base_R[0], y - self.base_R[1], z - self.base_R[2])

        joints_L = inverse_kinematics(xL, yL, zL)[0] + [0.0, 0.0]
        #joints_R = inverse_kinematics(xR, yR, zR)[0] + [0.0, 0.0]

        # publish left
        msg_L = JointState()
        msg_L.header.stamp = now
        msg_L.name = self.names
        msg_L.position = joints_L
        self.pub_L.publish(msg_L)

        # publish right
        '''msg_R = JointState()
        msg_R.header.stamp = now
        msg_R.name = self.names
        msg_R.position = joints_R
        self.pub_R.publish(msg_R)'''
        

    def timer_callback(self):
        now = self.get_clock().now().to_msg()


        x = random.uniform(-0.3, 0.3)
        y = random.uniform(-0.3, 0.3)
        z = 0.2

        # transform into each base frame
        xL, yL, zL = (x - self.base_L[0], y - self.base_L[1], z - self.base_L[2])
        xR, yR, zR = (x - self.base_R[0], y - self.base_R[1], z - self.base_R[2])

        # run IK
        joints_L = inverse_kinematics(xL, yL, zL)[0] + [0.0, 0.0]
        joints_R = inverse_kinematics(xR, yR, zR)[0] + [0.0, 0.0]

        # publish left
        msg_L = JointState()
        msg_L.header.stamp = now
        msg_L.name = self.names
        msg_L.position = joints_L
        self.pub_L.publish(msg_L)

        # publish right
        msg_R = JointState()
        msg_R.header.stamp = now
        msg_R.name = self.names
        msg_R.position = joints_R
        self.pub_R.publish(msg_R)



def main(args=None):
    rclpy.init(args=args)
    publisher = position_pub()
    try:
        rclpy.spin(publisher)
    except Exception as e:
        publisher.destroy_node()
        rclpy.shutdown()
        print(e)


'''if __name__ == "__main__":
    main()'''
