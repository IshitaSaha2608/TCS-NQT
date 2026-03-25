# Given an array of numbers, find the mean and median of the array.
def MeanMedian(arr):
    n= len(arr)
    total=sum(arr)
    mean_val= total/n
    median=0
    if n%2==1:
        median=arr[n//2]
    else:
        m= (arr[n//2-1] + arr[n//2])        
        median= m/2
    return mean_val, median

print(MeanMedian([1,2,3,4,5,6,7,8]))
print(MeanMedian([1,2,3,4,5,6,7,8,9,10]))
        
        