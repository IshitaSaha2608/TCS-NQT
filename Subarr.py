# Find all the subarrays of a given array that sum up to a target value
def Subarr(arr,target):
    for i in range (0,len(arr),+1):
        sum=0
        for j in range (i,len(arr),+1):
            sum+= arr[j]
            if(sum == target):
                printarr(arr,i,j)
    
def printarr(arr,n,m):
    print(arr[n:m+1])

Subarr([3,4,-7,1,3,3,1,-4] , 7)
            