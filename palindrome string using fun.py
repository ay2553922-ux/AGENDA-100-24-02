def is_palindrome(text):
    return text == text[::-1]

text = input("Enter a string: ")

if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a palindrome")
    
    #output:
    #enter a string: madam
    #palindrome
    #enter a string: hello
    #not a palindrome