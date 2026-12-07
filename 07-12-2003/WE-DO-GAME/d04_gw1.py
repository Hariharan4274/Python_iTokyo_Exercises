# File: d04_gw1.py - Day 04 Game WE DO Q1: Find the usable console dimensions
# Program starts here

# Target usable console size
width = 120
height = 25

# Count usable columns using a loop
col_count = 0
for col in range(width):
    col_count = col_count + 1

# Count usable rows using a loop
row_count = 0
for row in range(height):
    row_count = row_count + 1

# Display console dimensions
print("Example result for the following questions")
print(f"Usable width: {col_count} columns")
print(f"Usable height: {row_count} rows")

# Program ends here
