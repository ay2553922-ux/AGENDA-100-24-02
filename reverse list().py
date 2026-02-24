lst = list(map(int, input("Enter elements: ").split()))
rev = []

for i in range(len(lst)-1, -1, -1):
    rev.append(lst[i])

print(rev)

#output:
#enter elements: 1 2 3 4 5
#[5, 4, 3, 2, 1]