import time
import sys

# Function to print slowly
def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # New line

# Heart shape pattern
heart = [
    "  **   **  ",
    " **** **** ",
    "***********",
    " ********* ",
    "  *******  ",
    "   *****   ",
    "    ***    ",
    "     *     "
]

# Print heart with colors (ANSI escape codes)
for line in heart:
    print(f"\033[91m{line}\033[0m")  # 91 = Red

time.sleep(1)
slow_print("Hey there! 😎", 0.1)
slow_print("Python says: You are awesome! 💖", 0.05)
slow_print("Keep smiling and coding! 🚀", 0.05)
