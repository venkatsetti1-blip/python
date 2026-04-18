#wap to find sum of 1 to n numbers
"""n=int(input("enter the value"))
sum=0
for i in range(1,n+1):
 sum=sum+i
print("the sum of", n, "numbers",sum)"""
#wap to print n to 1
"""n=int(input("enter the value"))
sum=0
for i in range(n,0,-1):
 sum=sum+i
print("the sum of", n, "numbers=",sum)"""
#wap to print cube of 1 to n numbers
"""n=int(input("enter the value"))
sum=0
for i in range(1,n+1):
  print(i*i*i)
  sum=sum(i*i*i)
print("the vubes sum of 1 to n=",sum)"""
#wap to get number of digits in a number
"""n=int(input("enter the num:"))
count=0
while(n>0):
  digit=n%10
  count=count+1
  n=n//10
  print("the digits count in given num=",count)"""
  #wap to get sum of digits in a number 
"""n=int(input("enter the num:"))
sum=0
while(n>0):
   sum=sum+(n%10)
   n=n//10
print("the digits  in given num=",sum)"""
 #wap to get product of digits in a number  
"""n=int(input("enter the num:"))
product=1
while(n>0):
   product=product*(n%10)
   n=n//10
print("the digits  in given num=",product)"""
#wap to find sum of digit cubes of number 
"""n=int(input("enter the num:"))
sum=0
while(n>0):
   sum=sum+(n%10)*(n%10)*(n%10)
   n=n//10
   print("the sum of digitcubes of num is=",sum)"""
#wap to check armstrong number or not
"""n=int(input("enter the num:"))
n=abs(n)
temp=n
sum=0
while(n>0):
   sum=sum+(n%10)*(n%10)*(n%10)
   n=n//10
if temp==sum:
   print("number is armstrong")
else:
   print("number is not armstrong")"""
#wap to reverse number
"""n=int(input("enter the num:"))
n=abs(n)
temp=n
rev=0
while(n>0):
   rev=rev*10+(n%10)
   n=n//10
print("reverse of num is:",rev)"""
#wap to check number is polindome
"""n=int(input("enter the num:"))
n=abs(n)
temp=n
rev=0
while(n>0):
   rev=rev*10+(n%10)
   n=n//10  
if temp==rev:
   print("number is polindrome")
else:
   print("number is not polindrome")"""
#wap to find factorial of a number
"""n=int(input("enter the num:"))
fact=1
while(n>0):
   fact=fact*n
   n=n-1
   print("the factorial of num=",fact)"""
#wap to even number 1 to n
"""n=int(input("enter the num:"))
for i in range(2,n+1,2):
  print(i)"""
#wap to factors of number 
"""n=int(input("enter the num:"))
count=0
i=1
while(i<=n):
    if(n%i==0):
        print(i)
        count=count+1
    i=i+1
print("the factors count is=",count)"""
#wap to check number is prime or not  
"""n=int(input("enter the num:"))
count=0
i=1
while(i<=n):
    if(n%i==0):
        count=count+1
    i=i+1
if count==2:
    print("number is prime")
else:
    print("number is not prime")
#wap to simple interest 
p=int(input("enter the principal amount"))
r=int(input("enter the rate interest(% per year):"))
t=int(input("enter the time period:"))
si=(p*r*t)/100
total=p+si
print(total)
#wap convert Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32

print(f"{celsius}°C = {fahrenheit}°F")
#wap nested loop
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="")
    print("")   """
i=1
while(i<6):
    j=1
    while(j<=i):
        print(i,end="")
        j=j+1
        print(" ")
        i=i+1
        





  







   
