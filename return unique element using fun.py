def unique_elements(lst):
    unique = []
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique

lst = list(map(int, input("Enter elements separated by space: ").split()))
print(unique_elements(lst))

#output:
#enter elements separated by space: 1 2 3 2 4 1
#[1, 2, 3, 4]