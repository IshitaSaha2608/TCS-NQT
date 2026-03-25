# Given an array of numbers, count the number of elements that are greater than the previous element in the array.
def CountMaxPost(arr):
    if len(arr) ==0:
        return 0
    count=1
    max_val=arr[0]
    for i in range(1,len(arr),+1):
        if max_val<arr[i]:
            count+=1
            max_val=arr[i]
    return count

ls= list(map(int,input("Enter array elements: ").split()))
print(CountMaxPost(ls))

#Enter array elements: 7 4 8 2 9
#3
