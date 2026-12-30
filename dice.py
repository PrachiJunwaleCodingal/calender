import random

def rolldice():
    number=random.randint(1,6)
    print("You rolled: ",number)

while True:
    choice=input("Do you want to roll the dice ?(yes/no): ")
    if choice.lower()=="yes":
        rolldice()
    elif choice.lower()=="no":
        print(" Thanks for playing ")
        break
    else:
        print(" Invalid choice. PLease enter yes or no.")
