from random import randint
n=randint(1,30)
a=-1
guess=0
while a!=n:
    guess+=1
    a=int(input("enter a number between (1,30): "))
    if a > n:
        print(f"Enter a lower number please {a}")
    else:
        print(f"Enter a higher number please {a}")
    
print(f"you guess correfct number and your guess is {n} and guess count is {guess}")