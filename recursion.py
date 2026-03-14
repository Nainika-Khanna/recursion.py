# Day 7 - Python Recursion

# Recursion = function calling itself
# Key terms:
# Base Case -> where recursion stops
# Recursive Case -> function calls itself with smaller input
# Call Stack -> stores each function call

print("----- RECURSION BASICS -----")


# Factorial using recursion
# n! = n * (n-1)!

def factorial(n):
    # base case
    if n == 0 or n == 1:
        return 1

    # recursive case
    return n * factorial(n-1)


print("\nFactorial Example")
print("5! =", factorial(5))
print("3! =", factorial(3))


# Sum of first n numbers
# sum(n) = n + sum(n-1)

def sum_n(n):
    # base case
    if n == 0:
        return 0

    # recursive case
    return n + sum_n(n-1)


print("\nSum Example")
print("Sum till 5 =", sum_n(5))
print("Sum till 10 =", sum_n(10))


# Print numbers from n to 1

def print_desc(n):

    # base case
    if n == 0:
        return

    print(n)

    # recursive call
    print_desc(n-1)


print("\nPrint n -> 1")
print_desc(5)


# Print numbers from 1 to n

def print_asc(n):

    # base case
    if n == 0:
        return

    # recursion first
    print_asc(n-1)

    print(n)


print("\nPrint 1 -> n")
print_asc(5)


# Power using recursion
# a^b = a * a^(b-1)

def power(a, b):

    # base case
    if b == 0:
        return 1

    # recursive case
    return a * power(a, b-1)


print("\nPower Example")
print("2^5 =", power(2,5))
print("3^4 =", power(3,4))


# Fibonacci using recursion
# F(n) = F(n-1) + F(n-2)

def fibonacci(n):

    # base cases
    if n == 0:
        return 0

    if n == 1:
        return 1

    # recursive relation
    return fibonacci(n-1) + fibonacci(n-2)


print("\nFibonacci Example")
for i in range(8):
    print(fibonacci(i), end=" ")


# Count digits using recursion

def count_digits(n):

    # base case
    if n == 0:
        return 0

    # recursive case
    return 1 + count_digits(n // 10)


print("\n\nCount Digits Example")
print("Digits in 54321 =", count_digits(54321))


# Reverse a number using recursion

def reverse_number(n, rev=0):

    # base case
    if n == 0:
        return rev

    # recursive step
    rev = rev*10 + n%10

    return reverse_number(n//10, rev)


print("\nReverse Number Example")
print("Reverse of 12345 =", reverse_number(12345))


# Important recursion notes

# Always have a base case
# Problem should reduce each step
# Recursion uses call stack memory
# Too deep recursion -> RecursionError
# Sometimes loops are faster than recursion