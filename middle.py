a=int(input("enter the value :"))
b=int(input("enter the value :"))
c=int(input("enter the value :"))
#wap to find the middle among three numbers.
if a<b and a<c or a>c and a<b:
    print("The middle number is",a)
elif b>a and b<c or b>c and b<a:
    print("The middle number is",b)
else:
    print("hTe middle number is",c)