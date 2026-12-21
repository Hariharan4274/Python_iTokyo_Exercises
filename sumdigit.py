import math
import os
import sys
import time

def run_donut():
    A, B = 0.0, 0.0
    chars = ".,-~:;=!*#$@"
    
    # Hide cursor for cleaner animation
    sys.stdout.write("\x1b[?25l")
    
    try:
        while True:
            z = [0] * 1760
            b = [' '] * 1760
            
            for j in range(0, 628, 7):      # theta: 0 to 2*pi
                for i in range(0, 628, 2):  # phi: 0 to 2*pi
                    c = math.sin(i / 100)
                    d = math.cos(j / 100)
                    e = math.sin(A)
                    f = math.sin(j / 100)
                    g = math.cos(A)
                    h = d + 2
                    D = 1 / (c * h * e + f * g + 5)
                    l = math.cos(i / 100)
                    m = math.cos(B)
                    n = math.sin(B)
                    t = c * h * g - f * e
                    
                    # 3D coordinates projected to 2D screen (80x22)
                    x = int(40 + 30 * D * (l * h * m - t * n))
                    y = int(12 + 15 * D * (l * h * n + t * m))
                    o = int(x + 80 * y)
                    
                    # Surface normal / luminance index
                    N = int(8 * ((f * e - c * d * g) * m - c * d * e - f * g - l * d * n))
                    
                    if 0 <= y < 22 and 0 <= x < 80 and D > z[o]:
                        z[o] = D
                        b[o] = chars[N if N > 0 else 0]
            
            # Move cursor to top-left and print frame
            sys.stdout.write("\x1b[H")
            for k in range(1760):
                sys.stdout.write(b[k] if k % 80 else '\n')
            sys.stdout.flush()
            
            A += 0.04
            B += 0.02
            time.sleep(0.03)
            
    except KeyboardInterrupt:
        # Restore cursor on Ctrl+C exit
        sys.stdout.write("\x1b[?25h\n")

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    run_donut()
