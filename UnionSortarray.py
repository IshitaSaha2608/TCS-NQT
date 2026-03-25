# Union of two arrays without duplicates and sort the result in ascending order
def UnionSort(arr1,arr2):
    union=set()
    for i in arr1:
        union.add(i)
    for i in arr2:
        union.add(i)
    result=sorted(union)
    print(result)

UnionSort([1,2,3,4,6], [2,3,5])