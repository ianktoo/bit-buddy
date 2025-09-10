# Lesson 03

# run function
def run():
    print("\nLet's build a step counter with micro:bit!")
    print("Step 1: Open MakeCode (https://makecode.microbit.org)")
    print("Step 2: Create a variable called steps from the 'Variables' menu on the toolbox.")
    print("Step 3: Use the on shake block from the 'input' menu on the toolbox, to detect movement.")
    print("Step 4: In the block, add changes steps by 1")
    print("Step 5: Show the number of steps on the led screen by dragging the show number block from the toolbox to below the change steps by 1 block on the on shake block. ")

    while True:
        response = input("\nDid your micro:bit count your steps?").strip().lower()
        if response == "yes":
            print("\nYou did it! Good job! Go show your friends and see who gets the most steps!")
            print("Bonus: Get creative and add a beep sound!")
            break
        elif response == "no":
            print("🧐 Mmmh..  make sure you used the on shake block and updated the variable 'steps' correctly.")
        elif response == "help":
            print("Tip: You need to initialize 'steps' to 0 and use the 'show number' block to display it." )
        else:
            print("🤔 I didn't quite catch that. Try typing 'yes', 'no' or 'help'.")