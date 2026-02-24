lst = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter K: "))

k = k % len(lst)
rotated = lst[k:] + lst[:k]

print(rotated)

#output:
#enter elements: 1 2 3 4 5
#enter K: 2
#[3, 4, 5, 1, 2]