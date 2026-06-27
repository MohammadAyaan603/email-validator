import random
import time

angry_list = [
    "Repel evil with what is better, and your enemy will become like a close friend. (Qur’an 41:34)",
    "Indeed, Allah loves those who rely upon Him. (Qur’an 3:159)",
    "The strong is not the one who overcomes people by his strength, but the one who controls himself while in anger.",
    "If one of you is angry while standing, let him sit down. If anger leaves him, good; otherwise, let him lie down."
]

happy_list = [
    "If you are grateful, I will surely increase you [in favor]. (Qur’an 14:7)",
    "He who does not thank people, does not thank Allah.",
    "Say, in the bounty of Allah and in His mercy — in that let them rejoice; it is better than what they accumulate. (Qur’an 10:58)"
]

sad_list = [
    "Verily, with hardship comes ease. (Qur’an 94:6)",
    "Do not despair of the mercy of Allah. (Qur’an 39:53)",
    "But they plan, and Allah plans. And Allah is the best of planners.",
    "No fatigue, nor disease, nor sorrow, nor sadness, nor hurt, nor distress befalls a Muslim, even if it were the prick he receives from a thorn, but that Allah expiates some of his sins for that."
]

while True:
    mood = input("How is your mood today? ANGRY/HAPPY/SAD or QUIT: ").lower()

    if mood == "angry":
        print("Thinking of a calming reminder...")
        time.sleep(2)   # pause for 2 seconds
        print(random.choice(angry_list))

    elif mood == "happy":
        print("Finding a joyful reminder...")
        time.sleep(2)
        print(random.choice(happy_list))

    elif mood == "sad":
        print("Looking for a hopeful reminder...")
        time.sleep(2)
        print(random.choice(sad_list))

    elif mood == "quit":
        print("Goodbye! Stay blessed.")
        break

    else:
        print("Invalid input. Please type ANGRY, HAPPY, SAD, or QUIT.")
