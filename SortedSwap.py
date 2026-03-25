# Given an array of numbers, sort the array in ascending order using the swap method.
def Sorted(arr):
    for i in range (0,len(arr),+1):
        for j in range(i+1, len(arr),+1):
            if arr[i] > arr[j]:
                arr[i], arr[j]= arr[j], arr[i]
    print(arr)
Sorted([6,5,5,6,7,7,5,6, 7])