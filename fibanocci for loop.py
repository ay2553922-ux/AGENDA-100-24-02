N = int(input("Enter number of terms: "))

a, b = 0, 1

for i in range(N):
    print(a, end=" ")
    a, b = b, a + b
    
    #output:
    #enter number of terms: 8
    #0 1 1 2 3 5 8 13