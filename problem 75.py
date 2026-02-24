set1 = set(map(int, input("Enter first set elements: ").split()))
set2 = set(map(int, input("Enter second set elements: ").split()))

result = set1.symmetric_difference(set2)
print(result)

#output:
#enter first set elements: 1 2 3 4 5
#enter second set elements: 4 5 6 7 8
#{1, 2, 3, 6, 7, 8}