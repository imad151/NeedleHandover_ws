'''
paste this script in isaac sim script editor or use with launch file
'''
import asyncio
import rclpy
import numpy as np
from scipy.spatial.transform import Rotation as R

from isaacsim.core.api import World
from needlepose_msg.msg import NeedlePose


try:
    rclpy.init()
except:
    print("rclpy already initialized.")


async def matrix_publisher_task():
    node = rclpy.create_node("matrix_pub")
    pub = node.create_publisher(NeedlePose, "needle_pose", 10)

    world = World()
    try:
        from isaacsim.core.prims import SingleXFormPrim
        needle = world.scene.add(SingleXFormPrim("/World/needle_sdf", name="needle"))
    except:
        needle = world.scene.get_object("needle")


    msg = NeedlePose()

    while rclpy.ok():
        pos, orient = needle.get_world_pose()

        rot_mat = R.from_quat([orient[1], orient[2], orient[3], orient[0]]).as_matrix()

        mat = np.eye(4)
        mat[:3, :3] = rot_mat
        mat[:3, 3] = pos

        msg.matrix = mat.flatten().tolist()
        pub.publish(msg)

        await asyncio.sleep(0.5) 

    node.destroy_node()
    rclpy.shutdown()


asyncio.ensure_future(matrix_publisher_task())
