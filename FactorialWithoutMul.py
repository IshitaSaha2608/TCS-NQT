# Python program to find factorial of a number without using multiplication operator
def Factorial(n):
    fact=n
    if n ==0 or n==1:
        return 1
    for i in range(1,n):
        sum=0
        for _ in range(i):
            sum+=fact
        fact=sum
    return fact
print(Factorial(5))
print(Factorial(3))
print(Factorial(6))
        