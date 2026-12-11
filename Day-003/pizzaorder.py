print("welcome to the pizza deliveries")
size=input("enter the pizza size you want? S or M or L?")
pepp=input("do you want pepporoni ony uor pizza? y or n?")
extra_cheese=input("do you want extra cheese?y or n?")
bill=0
if size=="L":
    bill=25
elif size=="M":
    bill=20
elif size=="S":
    bill=15
else:
    print("you typed the wrong inputs")
if pepp=="y":
    if size=="S":
        bill+=2
    else:
        bill+=3
if extra_cheese=="y":
    bill+=1
print(f"your total bill is ${bill}")