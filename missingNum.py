# Find the missing number in the list of numbers from 1 to n
def TotalSum(n):
    totalsum=sum(n)
    return totalsum
def ActualSum(Len):
    actsum=0
    for i in range (1,Len+1,+1):
        actsum= actsum+i
    return actsum
    
def MissingNum(Len, n):
    miss = ActualSum(Len) - TotalSum(n)
    print(miss)

MissingNum(10, [6,1,2,8,3,4,7,10,5])
MissingNum(5, [1,2,3,5])