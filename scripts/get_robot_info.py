
#! /usr/bin/env python

import sys
import copy
import rospy
import moveit_commander
import moveit_msgs.msg
import geometry_msgs.msg

moveit_commander.roscpp_initialize(sys.argv)
rospy.init_node('panda_get_robot_info', anonymous=True)

robot = moveit_commander.RobotCommander()
scene = moveit_commander.PlanningSceneInterface()
group = moveit_commander.MoveGroupCommander("panda_arm")
display_trajectory_publisher = rospy.Publisher('/move_group/display_planned_path', moveit_msgs.msg.DisplayTrajectory, queue_size=1)

group_variable_values = group.get_current_joint_values()

group_variable_values[5] = -1.5  # panda_joint6
group.set_joint_value_target(group_variable_values)

plan2 = group.plan()
group.go(wait=True)


# get the reference frame for a certain group by executing this line:
print ("Reference frame: %s" % group.get_planning_frame())


# get the end effector link for a certain group by executing this line:
print ("End effector: %s" % group.get_end_effector_link())


#  get a list with all of the groups of the robot, like this:
print ("Robot Groups:")
print (robot.get_group_names())


# get the current joint values for a certain group by executing this line:
print ("Current Joint Values:")
print (group.get_current_joint_values())


# get the current Pose of the end-effector of the robot, like this:
print ("Current Pose:")
print (group.get_current_pose())


# check the general status of the robot
print ("Robot State:")
print (robot.get_current_state())


rospy.sleep(5)

moveit_commander.roscpp_shutdown()


## output
# Reference frame: base_footprint
# End effector: wrist_roll_link
# Robot Groups:
# ['arm', 'gripper']
# Current Joint Values:
# [1.3200173001120437, 1.3999475266148327, -0.19982267739002602, 1.7199800290512002, 2.6902028288589008e-05, 1.6600028407846805, 2.0818285888957178e-05]
# Current Pose:
# header:
#   seq: 0
#   stamp:
#     secs: 2104
#     nsecs: 426000000
#   frame_id: "base_footprint"
# pose:
#   position:
#     x: 0.05532024939298375
#     y: -0.13963204651534064
#     z: 0.9713051028583461
#   orientation:
#     x: 0.45980282149809365
#     y: -0.5031821924731975
#     z: 0.5115902582584019
#     w: 0.5231294812714725
# Robot State:
# joint_state:
#   header:
#     seq: 0
#     stamp:
#       secs: 0
#       nsecs:         0
#     frame_id: "base_footprint"
#   name:
#     - l_wheel_joint
#     - r_wheel_joint
#     - torso_lift_joint
#     - bellows_joint
#     - head_pan_joint
#     - head_tilt_joint
#     - shoulder_pan_joint
#     - shoulder_lift_joint
#     - upperarm_roll_joint
#     - elbow_flex_joint
#     - forearm_roll_joint
#     - wrist_flex_joint
#     - wrist_roll_joint
#     - l_gripper_finger_joint
#     - r_gripper_finger_joint
#   position: [0.08820479436895212, -0.13615806044284895, 0.39998603257916737, 0.2066349796022614, 0.00035686301230519746, 0.002283156768265293, 1.3200173001120437, 1.3999475266148327, -0.19982267739002602, 1.7199800290512002, 2.6902028288589008e-05, 1.6600028407846805, 2.0818285888957178e-05, 0.04985029187100182, 0.049878473131743206]
#   velocity: []
#   effort: []
# multi_dof_joint_state:
#   header:
#     seq: 0
#     stamp:
#       secs: 0
#       nsecs:         0
#     frame_id: "base_footprint"
#   joint_names: []
#   transforms: []
#   twist: []
#   wrench: []
# attached_collision_objects: []
# is_diff: False
