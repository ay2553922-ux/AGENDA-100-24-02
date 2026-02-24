lst1 = list(map(int, input("Enter first list: ").split()))
lst2 = list(map(int, input("Enter second list: ").split()))

merged = lst1 + lst2
result = []

for num in merged:
    if num not in result:
        result.append(num)

print(result)

#output:
#enter first list: 1 2 3
#enter second list: 3 4 5 
#[1, 2, 3, 4, 5]