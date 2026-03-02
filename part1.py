def is_palindrome(text):
    return text == text[::-1]

# Example
word = "madam"
if is_palindrome(word):
    print("Palindrome")
else:
    print("Not Palindrome")
