print("welcome to the rollercoaster")
height=int(input("whats your heinght in cm?"))
age=int(input("whats your age?"))
bill=0
if height>=120:
    if age>45 and age<55:
        bill=0
        print("you can ride for free")
    elif age>18:
        bill=12
        print("you need to pay 12 dollars")
    elif age>=12 and age <=18:
        bill=7
        print("you need to pay 7 dollars")
    else:
        bill=5
        print("you need to pay 5 dollars")
    want_photo=input("y for a photo and n for no photo")
    if want_photo=="y":
        bill=bill+3
        print(f"your final bill is {bill}")
    else:
        print(f"your total bill is {bill}")
else:
    print("you cant ride the rollarcoaster")