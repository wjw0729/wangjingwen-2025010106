#!/usr/bin/env python3
import rospy
from beginner_tutorials.srv import AddTwoInts, AddTwoIntsResponse

def handle_add_two_ints(req):
    result = req.a + req.b
    rospy.loginfo("Received: a=%d, b=%d, sum=%d" % (req.a, req.b, result))
    return AddTwoIntsResponse(result)

def add_two_ints_server():
    rospy.init_node('add_two_ints_server')
    rospy.Service('/add_two_ints', AddTwoInts, handle_add_two_ints)
    rospy.loginfo("Service /add_two_ints is ready.")
    rospy.spin()

if __name__ == '__main__':
    add_two_ints_server()
