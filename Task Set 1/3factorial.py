def factorial(n):
    # this will check the number is negative
    if n < 0:
        return "Invalid input. Factorial is not defined for negative numbers."
    
    result = 1
    # Multiply from 2 to n
    for i in range(2, n + 1):
        result *= i
    return result
try:
    n = int(input("Enter a non-negative integer: "))
    print("Factorial is:", factorial(n))
except ValueError:
    print("Invalid input! Please enter an integer.")


# --- Test Cases ---
print("\n--- Test Cases ---")
print("factorial(0) =>", factorial(0))    # 1 
print("factorial(1) =>", factorial(1))    # 1
print("factorial(5) =>", factorial(5))    # 120
print("factorial(7) =>", factorial(7))    # 5040
print("factorial(-3) =>", factorial(-3))  # Invalid input
