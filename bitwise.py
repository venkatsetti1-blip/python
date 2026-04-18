a=int(input("enter the value:"))
b=int(input("enter the value:"))

a=a&b
print("the bitwise AND is:",a)
a=a/b
print("the bitwise OR is:",a)
a=a^b
print("the bitwise XOR is:",a)
a=~a
print("the bitwise NOT is:",a)
a=a<<2
print("the left shift  is:",a)
a=a>>2
print("the right shift is:",a)