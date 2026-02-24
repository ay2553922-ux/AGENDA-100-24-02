lst = list(map(int, input("Enter elements: ").split()))
even = []
odd = []

for num in lst:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even:", even)
print("Odd:", odd)

#output:
#enter elements: 1 2 3 4 5 6 
#even: [2, 4, 6]
#odd: [1, 3, 5]