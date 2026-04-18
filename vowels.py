str=input("enter value:")
v=0
c=0
d=0
for ch in str:
    if ch in "aeioAEIOU":
        v=v+1
    elif ch.isalpha():
        c=c+1
    elif ch.isdigit():
        d=d+1
print("the number of vowels is:",v)     
print("the number of consonants is:",c)
print("the number of digits is:",d)
