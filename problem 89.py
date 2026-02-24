text = input("Enter string: ")
freq = {}

for ch in text:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)

#output:
#enter string: hello
#{'h': 1, 'e': 1, 'l': 2, 'o': 1}