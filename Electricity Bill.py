eb= float (input("How many electric units did you consume? "))
if 0<eb<=50:
    bill= eb*2.6
    subcharge= 25
elif 50<eb<=100:
    bill= 130 + ((eb-50)* 3.25)
    subcharge= 35
elif 100<eb<=200:
    bill= 130 + 162.5 +((eb-100)* 5.26)
    subcharge= 45
else:
    bill= 130 + 162.5+526+ ((eb-200)* 8.45)
    subcharge= 75

total= (subcharge+eb)
print (("\n Electricty Bill= %.2f") %total)