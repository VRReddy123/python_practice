'''Program 1 – Multiplication Table
Accept a number N from the user
Print multiplication table from N × 1 to N × 10
Format: 5 x 3 = 15 '''

num=int(input("Enter a number:"))
for i in range(1,11):
    print(f'{num} * {i} = {num*i}')
  
