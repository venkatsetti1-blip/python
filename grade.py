#wap to find grade of a student based on 5 subjects marks using if elif else statement
a=int(input("enter the marks of subject 1:"))
b=int(input("enter the marks of subject 2:"))
c=int(input("enter the marks of subject 3:"))
d=int(input("enter the marks of subject 4:"))
e=int(input("enter the marks of subject 5:"))
total=a+b+c+d+e
perc=(total/500)*100
print("the total marks",total,"percentage is:",perc)
if perc>=80:
    print("you get grade A")
elif perc>=70:
    print("you get grade B")
elif perc>=80:
    print("you get grade c")
elif perc>=60:
    print("you get grade D")
elif perc>=50:
    print("you get grade E")