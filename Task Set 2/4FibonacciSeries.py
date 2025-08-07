def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    # Start with the first two Fibonacci numbers
    fib = [0, 1]
    
    # Build the rest using a loop
    for i in range(2, n):
        next_num = fib[-1] + fib[-2]
        fib.append(next_num)
    
    return fib

try:
    n = int(input("Enter a non-negative integer: "))
    print("Fibonacci Series:", fibonacci(n))
except ValueError:
    print("Invalid input! Please enter an integer.")

# --- Test Cases ---
print("\n--- Test Cases ---")
print("fibonacci(0) =>", fibonacci(0))  # []
print("fibonacci(1) =>", fibonacci(1))  # [0]
print("fibonacci(2) =>", fibonacci(2))  # [0, 1]
print("fibonacci(5) =>", fibonacci(5))  # [0, 1, 1, 2, 3]
print("fibonacci(10) =>", fibonacci(10))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])