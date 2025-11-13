import time
import sys
import random

# Function to print text slowly
def slow_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print("\n")

# List of comforting messages
messages = [
    "Remember, {name}, every problem has a solution, even if it takes time. 🌟",
    "{name}, you are stronger than you think. Keep pushing forward. 💪",
    "Even the darkest night will end and the sun will rise, {name}. ☀️",
    "Mistakes are proof that you are trying, {name}. Don't give up! 🌈",
    "Breathe, relax, and remember that you are not alone, {name}. 🤝",
    "Small steps every day will lead to big changes over time, {name}. 🚀",
    "Your feelings are valid, {name}, and it’s okay to take your time. 💖",
    "Focus on what you can control and let go of what you cannot, {name}. 🌿",
    "Every challenge is an opportunity to grow, {name}. 🌱",
    "Believe in yourself, {name}, because you have amazing potential! ✨",
    "You are important, loved, and capable of great things, {name}. 💛",
    "Take a deep breath and know that things will get better, {name}. 🌸"
]

def main():
    print("Welcome to the Comforting Python Program 💖\n")
    
    # User inputs their name
    name = input("Enter your name: ")
    print(f"\nHello {name}, let's take a moment to feel better...\n")
    time.sleep(1)

    # Randomly display 5 comforting messages personalized
    for i in range(5):
        message = random.choice(messages).format(name=name)
        slow_print(message, delay=0.05)
        time.sleep(1)

    slow_print(f"Remember, {name}, you are amazing and you can overcome anything! 🌟")
    slow_print(f"Take care, keep smiling, {name}, and never lose hope. 💫")

if __name__ == "__main__":
    main()
