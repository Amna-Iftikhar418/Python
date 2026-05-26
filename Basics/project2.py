"""
High Score Tracker Game (Python)

- Generates random score
- Stores highest score in file
- Updates high score automatically
"""

import random

def game():
    print("You are playing game....")
    score = random.randint(1, 100)

    with open("hiscore.txt", "r") as f:
        hiscore = f.read()

        if hiscore == "":
            hiscore = 0
        else:
            hiscore = int(hiscore)

    print(f"Your score: {score}")

    if score > hiscore:
        with open("hiscore.txt", "w") as f:
            f.write(str(score))

    return score

game()
