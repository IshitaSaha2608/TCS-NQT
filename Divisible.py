# Given a number, check if it is divisible by 11. Return 1 if it is divisible, otherwise return 0.
def Divisible(n):
    num= int(n)
    if num%11==0:
        return 1
    else:
        return 0
print(Divisible("169"))
print(Divisible("0"))
print(Divisible("1441"))

#to check if the number is divisible by 11 or not just add the odd place digits and even place digits and check if the difference is 0 or divisible by 11 or not. If it is then the number is divisible by 11 otherwise not.
def Divisible(n):
    num= str(n)
    oddSum=0
    evenSum=0
    for i in range(len(num)):
        if i%2==0:
            oddSum+=int(num[i])
        else:
            evenSum+=int(num[i])
    if abs(oddSum-evenSum)%11==0:
        return 1
    else:
        return 0