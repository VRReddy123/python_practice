'''Program 3 – Simple Interest Calculator:
Inputs: principal, rate, and time
Formula: SI = (P * R * T) / 100
Display the result formatted to 2 decimal places '''

p=float(input("Enter principal amt:"))
r=float(input("Enter rate:"))
t=float(input("Enter time:"))
si=((p*r*t)/100)
print(f'simple interest = {si:.2f}')