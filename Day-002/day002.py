print("Welcome to the TIP CALCULATOR")
bill=float(input("what was the total bill?"))
tip=int(input("how much tip you want to give?10, 12 or 15?"))
people=int(input("how many people to split the bill into?"))
tip_amount=tip/100
total_bill_with_tip=bill*tip_amount+bill
per_person=total_bill_with_tip/people
print("each person has to pay:", per_person)