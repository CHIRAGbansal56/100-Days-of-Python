print("welcome to the treasure island.\nYour mission is to find the treasure.")
where=input("you are at a crossroad. where do you want to go?left or right?").lower()
if where=="left":
    choice=input("you are at a river now. swim or wait?").lower()
    if choice=="wait":
        door=input("you have 3 door in front of you. choose 1- red,blue or yellow?").lower()
        if door=="yellow":
            print("YOU WIN!")
        elif door=="red" or door=="blue":
            print("GAME OVER!")
        else:
            print("you choosed a door that didnt exist")
    else:
        print("GAME OVER!")
else:
    print("GAME OVER!")