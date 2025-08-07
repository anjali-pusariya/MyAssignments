def find_missing(arr, n):
    # sum of first n natural numbers: n*(n+1)//2
    # Subtracting the actual sum of array from expected sum to get the missing number
    return n * (n + 1) // 2 - sum(arr)

n = int(input("Enter the value of n: "))
arr = list(map(int, input(f"Enter {n - 1} numbers from 1 to {n}: ").split()))

print("Missing number is:", find_missing(arr, n))

print("Missing number is:", find_missing([1,2,3,5,6], 6)) #missing number is 4

