# File: d04_gw3.py - Day 04 Game WE DO Q3: Divide the box into three vertical panels
# Program starts here

# Panel widths and border count
board_width = 80
jumps_width = 12
info_width = 24
border_count = 4
total_width = board_width + jumps_width + info_width + border_count
total_height = 25
console_width = 120

# Check if console is wide enough
if console_width < total_width:
    print(f"Console too narrow: {console_width} columns. Need {total_width} columns.")
else:
    print(f"{board_width} + {jumps_width} + {info_width} + {border_count} = {total_width} columns")

    # Build horizontal border and header line
    border_line = "+" + "-" * board_width + "+" + "-" * jumps_width + "+" + "-" * info_width + "+"
    header_line = "|" + "Board".ljust(board_width) + "|" + "Jumps".ljust(jumps_width) + "|" + "Game info".ljust(info_width) + "|"
    empty_line = "|" + " " * board_width + "|" + " " * jumps_width + "|" + " " * info_width + "|"

    # Draw top border, header, and divider
    print(border_line)
    print(header_line)
    print(border_line)

    # Draw interior rows (30 total - 4 border/header rows = 26 rows)
    for row in range(total_height - 4):
        print(empty_line)

    # Draw bottom border
    print(border_line)

# Program ends here
