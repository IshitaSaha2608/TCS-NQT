#Check if number is relative number or not. Relative number is a number whose sum of the factorial of individual digits are equal
def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)

def RelativeNumber(n):
    num=str(n)
    sum=0
    for i in num:
        sum+=fact(int(i))
    
    if sum == n:
        return 1
    else:
        return 0

print(RelativeNumber(145))
print(RelativeNumber(14))