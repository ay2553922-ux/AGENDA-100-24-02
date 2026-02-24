lst = list(map(int, input("Enter elements: ").split()))
lst = list(set(lst))  # remove duplicates
lst.sort()
print(lst[-2])