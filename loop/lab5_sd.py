import math


def calc_sd(count):
    total = 0
    nums = []
    squares = []
    sq_total = 0

    for k  in range(count):
        y = int(input("Enter a number"))
        nums.append(y)

    for k in range(0, count):
        total = total + nums[k]

    u = total / count

    for k in range(0, count):
        num1 = (nums[k] - u) ** 2
        squares.append(num1)

    for k in range(0, count):
        sq_total = sq_total + squares[k]

    variance = sq_total / count
    return math.sqrt(variance)  # returning sd


def main():
    print(calc_sd(5))


main()