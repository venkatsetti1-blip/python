#Write a Python program to demonstrate the usage of Loop control statements available in Python programming.
for i in range(1, 6):
    if i == 4:
        continue 
    print(i)
    for i in range(1,6):
        if i==3:
            break  
        print(i)
        for i in range (1,6):
            if i==3:
                pass
            print(i)
            