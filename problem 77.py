text = input("Enter a string: ")
freq = {}

for ch in text:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)

#output:
#enter a string: hello world
#{'h': 1, 'e': 1, 'l': 2, 'o': 1}