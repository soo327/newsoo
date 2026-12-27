def power(base, exponent):
    return base ** exponent
print(power(2, 3))
print(power(2, 4))

def square_root(num):
    if num < 0:
        return "Cannot find square root of a negative number"
    return num ** 0.5

n = float(input("Enter a number to find its square root: "))

print("Square root is:", square_root(n))

# 5 = 1*2*3*4*5 = 120

def factorial(number):
    if number < 0:
        return "Factorial does not exist for negative numbers"
    if number == 0 or number == 1:
        return 1

    result = 1
    for i in range(1, number + 1):
        result = result * i
    return result

number = int(input('Enter a number: '))
print('factorial of', number, 'is', factorial(number))