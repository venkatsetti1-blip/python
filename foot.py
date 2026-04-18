#convert height of a person from foot, inches to cm
foot=int(input("enter the height in foot:"))
inches=int(input("enter the height in inches:"))
total_inches=foot*12+inches
cm=total_inches*2.54
print("the height in cm is:",cm)