def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s==s[::-1]

str1 = input("Enter a String: ")

# --- Result ---
if is_palindrome(str1):
    print("Yes, it's Palindrome.")
else:
    print("No, it's not Palindrome.")


# --- Test Cases ---
print(is_palindrome("naman"))
print(is_palindrome("madam"))      # True
print(is_palindrome("racecar"))    # True
print(is_palindrome("hello"))      # False
print(is_palindrome("nurses run")) # True (ignores space)
