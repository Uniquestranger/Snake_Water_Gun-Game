import random

computer = random.choice([0, -1, 1])

RevDic = {1: "Snake", -1: "Water", 0: "Gun"}
YourDic = {"S": 1, "W": -1, "G": 0}

youstr = input("Enter your choice : ").capitalize()

if youstr not in YourDic:
    print("Invalid choices...")
    exit()

else:
    you = YourDic[youstr]




print(f"Computer chose {RevDic[computer]} You chose {RevDic[you]}")

if computer == you:
    print("Its a Draw...")

else:
    if computer == 1 and you == 0:
        print("You Win !!!")

    elif computer == 1 and you == -1:
        print("You Lose !!!")

    elif computer == -1 and you == 0:
        print("You Lose !!!")

    elif computer == -1 and you == 1:
        print("You Win !!!")

    elif computer == 0 and you == -1:
        print("You Win !!!")

    elif computer == 0 and you == 1:
        print("You Lose !!!")

    else:
        print("Something went wrong...")