#an electricity bill calculator
def calculate_bill(units):
    if units <= 100:
        return units * 5
    elif units <= 100:
        return 100 * 8 + (units - 100) * 8
    else:
        return 100 * 5 + 100 * 8 + (units - 200) * 10
#surcharge of 10% >5000
    if bill>5000:
     bill=bill+(0.1*bill)
     #minimum bill 500
     if bill<500:
        bill=500
    return bill
# Example usage
units = int(input("Enter the number of units consumed: "))
bill = calculate_bill(units)
print(f"Your electricity bill is: Rs. {bill}")