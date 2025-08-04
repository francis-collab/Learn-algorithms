import re

def is_palindrome(s):
    """
    Checks if a given string is a palindrome.
    A palindrome reads the same forwards and backwards.
    """
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def is_phrase_palindrome(s):
    """
    Cleans up the phrase by removing non-alphanumeric characters
    and converting to lowercase before checking.
    """
    cleaned = re.sub(r'[^A-Za-z0-9]', '', s).lower()
    return is_palindrome(cleaned)

# 🌟 Example usage
print(is_phrase_palindrome("A man, a plan, a canal, Panama!"))   # True
print(is_phrase_palindrome("Was it a car or a cat I saw?"))      # True
print(is_phrase_palindrome("This is not a palindrome"))          # False

print(is_palindrome("madam"))         # True
print(is_palindrome("racecar"))       # True
print(is_palindrome("hello"))         # False
print(is_palindrome("12321"))         # True
print(is_palindrome("notapalindrome"))# False
