import math

N = int(input("Enter N: "))

for num in range(2, N + 1):
    is_prime = True
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=' ')
        
        #output:
        #Enter N: 20
        #2 3 5 7 11 13 17 19