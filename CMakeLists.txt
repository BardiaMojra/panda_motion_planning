cmake_minimum_required(VERSION 2.8.3)
project(panda_motion_planning)

find_package(catkin REQUIRED COMPONENTS
  roscpp
  rospy
  std_msgs
  geometry_msgs
  moveit_ros_planning_interface
)

catkin_package()

include_directories(${catkin_INCLUDE_DIRS})

install(PROGRAMS
  scripts/motion_planning_program.py
  scripts/joint_motion_program.py
  scripts/get_info.py
  scripts/get_robot_info.py
  scripts/moveitpy_ee_pose.py
  scripts/moveitpy_joint_position.py
  scripts/basic_concepts.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)

install(DIRECTORY launch
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)
