#!/usr/bin/env python3
import sys
import rospy
from beginner_tutorials.srv import AddTwoInts

def add_two_ints_client(x, y):
    rospy.wait_for_service('/add_two_ints')
    try:
        add_two_ints = rospy.ServiceProxy('/add_two_ints', AddTwoInts)
        resp = add_two_ints(x, y)
        return resp.sum
    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: %s" % e)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("usage: add_two_ints_client.py [a] [b]")
        sys.exit(1)
    a = int(sys.argv[1])
    b = int(sys.argv[2])
    rospy.init_node('add_two_ints_client')
    result = add_two_ints_client(a, b)
    rospy.loginfo("%d + %d = %d" % (a, b, result))
