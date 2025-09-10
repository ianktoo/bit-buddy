# Lesson 01
from http.client import responses

import time
from time import sleep


# run function
def run():
    print("\nLet's make your micro:bit flash a heart 💖")
    time.sleep(1)
    print("Step 1: Open MakeCode (https://makecode.microbit.org/) or connect your micro:bit via USB cable.")
    time.sleep(1)
    print("Step 2: Grab the 'show icon 💖' code block from the Basic menu on the tool box to the forever block in your workspace.")
    time.sleep(1)
    print("Step 3: Add a 'pause ms' block to make it blink.")
    time.sleep(1)
    print("Step 4: Add a 'clear screen block' to turn off the heart")
    time.sleep(1)
    print("Step 5: Repeat the blocks to make it flash again and again!")
    time.sleep(1)

    print("\nWant to get creative?")
    print("\nTry changing the icon to a smiley 😊, diamond 💎 or a ghost 👻")
    time.sleep(1)
    print("When you're done, press the reset button on your micro:bit to see it again.")
    print("If your micro:bit isn't working, check what you have built on the simulator!")

    while True:
        response = input("Did your light flash on the Micro:bit? (yes/no/help)").strip().lower()
        if response == "yes":
            time.sleep(1)
            print("Awesome! 🥳 You're a coding superstar! ✨")
        elif response == "no":
            time.sleep(1)
            print("😅 No worries! Double check your blocks and make sure your micro:bit is connected.")
        elif response == "help":
            time.sleep(1)
            print("🛠️ Tip: Make sure you added the pause block and used 'show icon' followed by clear screen block.'")
        else:
            time.sleep(1)
            print("\n🤔 I didn't quite catch that. Try typing 'yes', 'no' or 'help'.")
