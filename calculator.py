import math

def calculate_square_root(number):
    """Calculate the square root of a given number."""
    return math.sqrt(number)

if __name__ == '__main__':
    number = 64
    result = calculate_square_root(number)
    print(f'The square root of {number} is: {result}')
