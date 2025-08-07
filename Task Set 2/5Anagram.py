def is_anagram(str1, str2):
    # Remove spaces and convert to lowercase for fair comparison
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()

    # Sort both strings and compare
    return sorted(str1) == sorted(str2)

str1 = input("Enter 1st String: ")
str2 = input("Enter 2nd String: ")

# --- Result ---
if is_anagram(str1, str2):
    print("Yes, it's an anagram.")
else:
    print("No, it's not an anagram.")

