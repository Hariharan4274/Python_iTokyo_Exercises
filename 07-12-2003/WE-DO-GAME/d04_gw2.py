# File: d04_gw2.py - Day 04 Game WE DO Q2: Draw an outer box across the usable display
# Program starts here

# Box width and height
width = 120
height = 25

# Calculate interior dimensions
inner_width = width - 2
inner_rows = height - 2

print(f"Outer box: {width} columns × {height} rows")

# Top border
border_line = "+" + "-" * inner_width + "+"
print(border_line)

# Interior rows using a loop
for row in range(inner_rows):
    print("|" + " " * inner_width + "|")

# Bottom border
print(border_line)

# Program ends here
