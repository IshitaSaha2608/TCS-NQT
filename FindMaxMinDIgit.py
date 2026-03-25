# Given a number, find the maximum and minimum digit in the number. Return the maximum and minimum digit as a tuple (max_digit, min_digit).
def FindDigit(n):
    num = str(n)
    sorted(num)
    print(f"Min: {num[0]}")
    print(f"Max: {num[-1]}")
FindDigit(139)
FindDigit(3287)