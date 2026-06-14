import random

computer_win = 0
user_win = 0

option = ["stone","paper","scissor" ]

while True:
    user_pick = input("Enter One Of Them stone/paper/scissor or Q for quit ").lower()

    if(user_pick == "q"):
        break

    if(user_pick not in option ):
        continue

    random_number = random.randint(0,2)
    computer_pick = option[random_number]
    print("Computer Picked ",computer_pick,".")
    
    if(user_pick == "stone" and computer_pick == "scissor"):
        print("You Won ")
        user_win +=1

    elif(user_pick == "paper" and computer_pick == "stone"):
        print("You Won ")
        user_win +=1

    elif(user_pick == "scissor" and computer_pick == "paper"):
        print("You Won ")
        user_win +=1

    elif(user_pick == computer_pick):
        print("Tie ")

    else:
        print("You Lost")
        computer_win +=1
        
        
print("You Won ",user_win,"Times. ")
print("Computer Won ",computer_win,"Times.")
print("Good Byeee! ")
