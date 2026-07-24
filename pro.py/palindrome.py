def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]

word = input("Enter a word: ")

if is_palindrome(word):
    print(f'"{word}" is a Palindrome.')
else:
    print(f'"{word}" is not a Palindrome.')