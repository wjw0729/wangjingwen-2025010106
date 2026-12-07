#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

rospy.init_node('talker', anonymous=True)
pub = rospy.Publisher('chatter', String, queue_size=10)
rate = rospy.Rate(10)

count = 0
while not rospy.is_shutdown():
    msg = "hello world %d" % count
    pub.publish(msg)
    rospy.loginfo(msg)
    count += 1
    rate.sleep()
