import time
import sys
import random

# Function to print text slowly
def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Function for colorful emoji rain
def emoji_rain(emoji, lines=5, width=30):
    colors = ['91', '92', '93', '95', '96']  # ANSI colors: red, green, yellow, magenta, cyan
    for _ in range(lines):
        line = ''
        for _ in range(width):
            if random.random() < 0.2:  # 20% chance to put an emoji
                color = random.choice(colors)
                line += f"\033[{color}m{emoji}\033[0m"
            else:
                line += ' '
        print(line)
        time.sleep(0.2)

# Start of program
slow_print("Welcome to the Magical Python Fun Show! 🎉", 0.05)
time.sleep(0.5)

name = input("Enter your name: ")
slow_print(f"Hello, {name}! 😎 Let's have some fun! 💖", 0.05)
time.sleep(0.5)

# Emoji rain
slow_print("Here comes a rainbow of emojis for you!", 0.05)
emoji_rain('💫', lines=8)
time.sleep(0.5)

# Fun message
messages = [
    "Python says: You are awesome! 🌟",
    "Keep smiling and coding! 🚀",
    "Today is your day! ✨",
    "You are a superstar! 🌈"
]

slow_print(random.choice(messages), 0.07)
slow_print("Enjoy your coding adventure! 🎉💻", 0.05)
