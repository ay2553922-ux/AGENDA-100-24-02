keys = input("Enter keys: ").split()
values = list(map(int, input("Enter values: ").split()))

d = dict(zip(keys, values))
print(d)

#output:
#enter keys: a b c
#enter values: 1 2 3
#{'a': 1, 'b': 2, 'c': 3}