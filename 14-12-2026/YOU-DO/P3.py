robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}

print("All Equipment:", robotics.union(electronics))
print("Shared Equipment:", robotics.intersection(electronics))
print("Robotics Only:", robotics.difference(electronics))
print("Electronics Only:", electronics.difference(robotics))

symmetric = robotics.symmetric_difference(electronics)
exclusive = robotics.difference(electronics).union(electronics.difference(robotics))

print("Symmetric Difference:", symmetric)
print("Check:", symmetric == exclusive)
