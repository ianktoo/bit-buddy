# Lesson 2

# run function
def run():
    print("\nLets send secret messages between micro:bits!")
    print("Step 1: Open makecode (https://makecode.microbit.org) and create a new project. Give it a fun name!")
    print("Step 2: Drag in the 'radio set group' block to the 'on start' block and set it to your favorite number!" )
    print("Step 3: Drag in the 'On button A pressed' block from the input menu on the tool box.")
    print("Step 4: Drag in the 'On radio received ' block from the radio menu on the tool box.")
    print("Step 5: Drag in the 'Radio send number' block from the radio menu on the tool box to the 'On button A pressed' block.")
    print("Step 6: Add a 'if true then' block from the logic menu on the tool box.")
    print("Step 7: Add a '0 = 0' comparison block from the logic menu on the tool box to the true section of the 'if true then' block.' and replace it")
    print("Step 8: Drag the 'received' number variable from the 'on received' block and drag it to the first 0 of the comparison bloc in the 'if true then' block.' in the block below")
    print("Step 9: On the second 0, use your favorite number again.")
    print("Step 10: You can now test it out!")

    while True:
        response = input("Did your message get received? (yes/no/help)").strip().lower()
        if response == "yes":
            print("🎉 Mission accomplished! You’re officially a micro:bit spy!")
            break;
        elif response == "no":
            print("🕵️ Hmm... Make sure both micro:bits are on the same radio group and nearby.")
        elif response == "help":
            print("🛠️ Tip: Use 'radio send string' and 'show string receivedString' blocks.")
        else:
            print("🤔 I didn't quite catch that. Try typing 'yes', 'no' or 'help'.")

    print("Bonus: Can you send a message only your friend can decode?")