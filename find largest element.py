lst = list(map(int, input("Enter elements: ").split()))
largest = lst[0]

for num in lst:
    if num > largest:
        largest = num

print(largest)