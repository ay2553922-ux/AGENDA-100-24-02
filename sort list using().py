lst = list(map(int, input("Enter elements: ").split()))

for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        if lst[i] > lst[j]:
            lst[i], lst[j] = lst[j], lst[i]

print(lst)

#output:
#enter elements: 5 2 9 1 5 6
#[1, 2, 5, 5, 6, 9]