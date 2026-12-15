#!/usr/bin/env python3
import rospy
import tf2_ros
import math
from geometry_msgs.msg import TransformStamped
from turtlesim.msg import Pose

first_pose = None

def pose_callback(msg):
    global first_pose
    if first_pose is None:
        first_pose = (msg.x, msg.y)
    br = tf2_ros.TransformBroadcaster()
    t = TransformStamped()
    t.header.stamp = rospy.Time.now()
    t.header.frame_id = 'odom'
    t.child_frame_id = 'base_link'
    t.transform.translation.x = msg.x - first_pose[0]
    t.transform.translation.y = msg.y - first_pose[1]
    t.transform.translation.z = 0.0
    t.transform.rotation.x = 0.0
    t.transform.rotation.y = 0.0
    t.transform.rotation.z = math.sin(msg.theta / 2.0)
    t.transform.rotation.w = math.cos(msg.theta / 2.0)
    br.sendTransform(t)

def main():
    rospy.init_node('pose_to_tf')
    rospy.Subscriber('/turtle1/pose', Pose, pose_callback)
    rospy.spin()

if __name__ == '__main__':
    main()
