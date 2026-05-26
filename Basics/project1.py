"""
Snake Water Gun Game (Python CLI Game)

-1 = Water
 0 = Gun
 1 = Snake
"""

import random
while True:
    computer=random.choice([1,0,-1])
    you=input("Enter a number (s,w,g) and exit to stop: ")
    if(you=="exit"):
        print("Thanks for playing")
        break

    dic={
        "s":1,
        "w":-1,
        "g":0,
    }
    reverse_dic={
        1:"Snake",
        0:"Gun",
        -1:"Water"
    }
    if you not in dic:
        print("Please enter valid character")
        continue

    your_input=dic[you]
    
    print(f"You entered {reverse_dic[your_input]} and computer choose {reverse_dic[computer]}")

    if(computer == your_input):
        print("Game Draw")


    else:
        if(computer == -1 and your_input==1):
            print("You Win")
        elif(computer==-1 and your_input ==0):
            print("You lose")
        elif(computer==0 and your_input ==1):
            print("You lose")
        elif(computer==0 and your_input ==-1):
            print("You win")
        elif(computer==1 and your_input ==-1):
            print("You lose")
        elif(computer==1 and your_input ==0):
            print("You win")
        else:
            print("Something went wrong")