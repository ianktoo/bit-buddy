# Lesson 01
from http.client import responses


# run function
def run():
    print("\nLet's make your micro:bit flash a heart 💖")
    print("Step 1: Open MakeCode (https://makecode.microbit.org/) or connect your micro:bit via USB cable.")
    print("Step 2: Grab the 'show icon 💖' code block from the Basic menu on the tool box to the forever block in your workspace.")
    print("Step 3: Add a 'pause ms' block to make it blink.")
    print("Step 4: Add a 'clear screen block' to turn off the heart")
    print("Step 5: Repeat the blocks to make it flash again and again!")

    print("\nWant to get creative?")
    print("Try changing the icon to a smiley 😊, diamond 💎 or a ghost 👻")
    print("When you're done, press the reset button on your micro:bit to see it again.")
    print("If your micro:bit isn't working, check what you have built on the simulator!")

    while True:
        response = input("Did your light flash on the Micro:bit? (yes/no/help").strip().lower()
        if response == "yes":
            print("Awesome! 🥳 You're a coding superstar! ✨")
        elif response == "no":
            print("😅 No worries! Double check your blocks and make sure your micro:bit is connected.")
        elif response == "help":
            print("🛠️ Tip: Make sure you added the pause block and used 'show icon' followed by clear screen block.'")
        else:
            print("🤔 I didn't quite catch that. Try typing 'yes', 'no' or 'help'.")
