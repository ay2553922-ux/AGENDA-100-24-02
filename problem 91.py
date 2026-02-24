text = input("Enter string: ")
words = text.split()
result = ""

for word in words:
    result += word[0].upper() + word[1:].lower() + " "

print(result.strip())

#output:
#enter string: hello world
#Hello World