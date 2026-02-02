from pyniryo import NiryoRobot, PoseObject

robot = NiryoRobot('10.10.10.10')

robot.calibrate_auto()

disc_quant = 4
disc_height = 0.005 # 5 mm = 0.005 m
approach_height = 0.08

pos1 = [0.199, 0.038, 0.07, 0.797, 1.495, 0.804] # Pose coordinates for bottom disc of stack 1 (Ned's right)
pos2 = [0.197, -0.058, 0.07, 0.089, 1.494, 0.039] # Pose coordinates for bottom disc of stack 2 (Ned's left)
home_pose = [0.14, -0.0, 0.203, 0.0, 0.759, -0.001] 

approach1 = pos1.copy()
approach1[2] = approach1[2] + approach_height # pos1 coordinates with approach height for z
approach2 = pos2.copy()
approach2[2] = approach2[2] + approach_height # pos2 coordinates with approach height for z

pos3 = pos1.copy()
pos3[2] = pos3[2] + 0.015 # Add (size of stack - 1 disc) to z

robot.move(PoseObject(*home_pose)) # Move to home pose

for i in range(disc_quant): # Loop disc_quant times

    # Grab from stack 1 (start with discs)
    robot.move(PoseObject(*approach1)) # Approach stack
    robot.move(PoseObject(*pos3)) # Move to above stack
    robot.grasp_with_tool() # Pick up disc
    robot.move(PoseObject(*approach1)) # Move away from stack
    print(pos3) # Output coordinates
    
    # Place into stack 2 (start empty)
    robot.move(PoseObject(*approach2)) # Approach stack
    robot.move(PoseObject(*pos2)) # Move to above stack
    robot.release_with_tool() # Drop disc
    robot.move(PoseObject(*approach2)) # Move away from stack
    print(pos2) # Output coordinates

    # Re-adjust stack heights
    pos2[2] = round(pos2[2] + disc_height, 3) # Add disc size to pos2's z
    pos3[2] = round(pos3[2] - disc_height, 3) # Subtract disc size from pos3's z

robot.move(PoseObject(*home_pose)) # Move to home pose
