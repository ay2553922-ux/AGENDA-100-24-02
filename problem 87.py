text = input("Enter string: ")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
    
    #output:
    #enter string: hello
    #not palindrome
    #enter string: madam
    #palindrome