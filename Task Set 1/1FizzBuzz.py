def fizzbuzz(n):
    for i in range(1,n+1):
        # checks and print at the place of multiples of both three and five print
        if i%3==0 and i%5==0:
            print("fizzbuzz")

        # checks and print at the place of multiples of only three
        elif i%3==0:
            print("fizz")

        # checks and print at the place of multiples of only five
        elif i%5==0:
            print("buzz")

        # this block will execute when none of above condition is true
        else:
            print(i)

try:
    n = int(input("Enter a non-negative integer: "))
    fizzbuzz(n)

except ValueError:
    print("Invalid input! Please enter an integer.")

# --- Test Cases ---
fizzbuzz(20)

''' o/p 
1
2
fizz
4
buzz
fizz
7
8
fizz
buzz
11
fizz
13
14
fizzbuzz
16
17
fizz
19
buzz '''