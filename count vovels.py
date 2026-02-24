text = input("Enter a string: ").lower()
count = 0

for ch in text:
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)

#output:
#Enter a string: Hello World
#Number of vowels: 3