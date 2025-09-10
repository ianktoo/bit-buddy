# fun fact / encouraging module

import random

def fun_fact():
    facts = [
        "Did you know? The micro:bit has an accelerometer that can detect movement!",
        "Fun fact: You can send secret messages between micro:bits using radio blocks!",
        "Micro:bits can play music too—just connect headphones or a buzzer!",
    ]
    print(random.choice(facts))

def cheer():
    cheers = [
        "You're doing amazing!",
        "Keep going, you're a real inventor!",
        "Coding like magic! You're the wizard!"
    ]
    print(random.choice(cheers))