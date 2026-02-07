# Function to calculate factorial of a non-negative integer

def factorial(n):
    """
    Calculate the factorial of a non-negative integer n.

    :param n: Non-negative integer
    :return: Factorial of n or raise ValueError for negative input
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    try:
        number = int(input("Enter a non-negative integer: "))
        result = factorial(number)
        print(f"Factorial of {number} is {result}.")
    except ValueError as e:
        print(e)
