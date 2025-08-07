#using bubble sort
def bubble_sort(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):  # last i elements are already sorted

            if lst[j] > lst[j + 1]:
                # Swap using Python list, here multiple assignment is done
                lst[j], lst[j + 1] = lst[j + 1], lst[j]


user_input = input("Enter numbers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# --- Sort and Print ---
bubble_sort(numbers)
print("Sorted list:", numbers)



# Test Case 1
numbers = [50, 1, 45, 2, 8]
bubble_sort(numbers)
print(numbers)  # Output: [1, 2, 4, 5, 8]

# Test Case 2
numbers = [1, 2, 3, 4, 5]
bubble_sort(numbers)
print(numbers)  # Output: [1, 2, 3, 4, 5] (already sorted)
