import random

activities = ["Reading", "Walking", "Drawing", "Music"]
activity = random.choice(activities)
duration = random.randint(5, 15)
print("Activity:", activity)
print("Duration:", duration, "minutes")
