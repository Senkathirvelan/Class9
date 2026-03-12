mc= input("Do you have a medical cause (Y/N)")
if mc== "Y":
    print("You are permitted to wriNte the exam")
else:
    atten=int (input("How much is your attendance percetage"))
    if atten>= 75:
        print("You can write the exam")
    else:
        print("You can't write the exam")