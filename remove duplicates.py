lst = list(map(int, input("Enter elements: ").split()))
result = []

for num in lst:
    if num not in result:
        result.append(num)

print(result)

#output:
#enter elements: 1 2 2 3 4 4 
#[1, 2, 3, 4]