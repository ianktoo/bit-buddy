# main file
from lessons import flashing_heart, step_counter, secret_message

def greeting():
    print("Hello there  👋, I am BitBuddy, your coding sidekick!")
    print("Ready to light up your micro:bit with some magic? ✨")


def menu():
    print("\nChoose a project: 👇")
    print("1. Flashing Heart 💖")
    print("2. Step counter 👟")
    print("3. Secret Message 🔒")
    choice = input("Enter 1, 2 or 3: ")
    return choice

def run():
    greeting()
    choice = menu()

    if choice == 1:
        flashing_heart.run()
    elif choice == 2:
        step_counter.run()
    elif choice == 3:
        secret_message.run()
    else:
        print("Try again!")

if __name__ == "__main__":
    run()