# Python program to find pairs in an array whose sum is even
def Pair(arr):
    count=0
    seen=set()
    for i in range (0,len(arr),+1):
        for j in range (i+1,len(arr),+1):
            if (arr[i]+arr[j])%2 ==0:
                current= tuple(sorted((arr[i],arr[j])))
                if current not in seen:
                    count+=1
                    print(f"({arr[i]},{arr[j]})", end=" ")
                    seen.add(current)
    print("\n",count)            
Pair([2,2,1,7,5,3,2,2,2])
#array=list(map(int,input("Enter:").split()))
#print(array)