''' Program 2 – Prime Numbers (1–100)
Use nested loops to find all prime numbers between 1 and 100
Print primes separated by commas
Display the total count of prime numbers'''


count = 0
primes=[]
for num in range(2, 101):   
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        primes.append(str(num))
        count += 1
print(', '.join(primes))
print("Total prime numbers:", count)