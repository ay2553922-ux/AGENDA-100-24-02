lst = list(map(int, input("Enter elements: ").split()))
freq = {}

for num in lst:
    freq[num] = freq.get(num, 0) + 1

print(freq)

#output:
#enter elements: 1 2 2 3 4 4 
#{1: 1, 2: 2, 3: 1, 4: 2}