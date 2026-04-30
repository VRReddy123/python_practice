'''Program 1 – Name & Age Calculator:
Accept user's name and age using input()
Print: "Hello [name]! In 5 years, you will be [age+5] years old."
Use f-string formatting '''

uname=input("Enter the user name:")
age=int(input("Enter the current age:"))
print(f'Hello {uname}! In 5 years, you will be {age+5} years old.')
