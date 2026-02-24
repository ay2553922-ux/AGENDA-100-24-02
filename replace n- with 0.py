lst = list(map(int, input("Enter elements: ").split()))

for i in range(len(lst)):
    if lst[i] < 0:
        lst[i] = 0

print(lst)

#output:
#enter elements: 1 -2 3 -4 5
#[1, 0, 3, 0, 5]