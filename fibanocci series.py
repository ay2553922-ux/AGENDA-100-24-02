N = int(input("Enter number of terms: "))

a, b = 0, 1
count = 0

while count < N:
    print(a, end=' ')
    next_num = a + b
    a = b
    b = next_num
    count += 1
    
    #output:
    #enter number of terms: 8
    #0 1 1 2 3 5 8 13
    
    