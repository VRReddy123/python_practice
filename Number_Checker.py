''' Program 2 – Number Checker:
Accept a number from the user
Print whether it is even or odd
Also determine if it is positive, negative, or zero
Handle float inputs using type casting '''

n=int(eval(input("Enter a number:")))
if n>0 and n%2==0:
	print(f'{n} is positive even number')
elif n>0 and n%2!=0:
	print(f'{n} is positive odd number')
elif n<0 and n%2==0:
	print(f'{n} is negative even number')
elif n<0 and n%2!=0:
	print(f'{n} is negative odd number')
else:
    print(f'{n} is zero')