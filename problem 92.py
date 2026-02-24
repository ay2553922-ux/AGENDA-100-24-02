sentence = input("Enter sentence: ")
words = sentence.split()

longest = max(words, key=len)
print(longest)

#output:
#I love programming in Python
#programming