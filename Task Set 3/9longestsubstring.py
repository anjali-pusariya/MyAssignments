def longest_unique_substring(s):

    '''
    Approach:
    - Using a sliding window with two pointers: `start` and `end`.
    - Maintain a set to track unique characters in the current window.
    - Expand the window by moving `end`, and shrink it by moving `start` when a duplicate is found.
    - Updating the maximum length at each step.
    '''
    char_set = set()
    start = 0
    max_length = 0


    for end in range(len(s)):
        while s[end] in char_set:
            char_set.remove(s[start])
            start += 1
        char_set.add(s[end])
        max_length = max(max_length, end - start + 1)

    return max_length

s = input("Enter a string: ")
print("Length of longest substring without repeating characters:", longest_unique_substring(s))
