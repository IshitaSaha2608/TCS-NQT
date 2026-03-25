# Given an array of integers, find the one that appears an odd number of times.
def CountOdd(ls):
    ele = {}
    for i in ls:
        if i in ele:
            continue
        else:
            count=ls.count(i)
            ele[i]=count
    for i in ele:
        if ele[i]%2 ==1:
            print(i)
    #print(ele)

CountOdd([1,1,2,2,2,3,3])
CountOdd([2,2,3,1,1])