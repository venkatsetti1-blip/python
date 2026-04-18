n=int(input("enter the number:"))
sum=0
product=1
m=n
while n>0:
    d=n%10
    sum=sum+d
    product=product+d
    n=n//10
if sum==product:
    print("the number is spy",m)
else:
    print("the number is not spy",m)
    #if 123 is a spy number then
    #1+2+3=6


