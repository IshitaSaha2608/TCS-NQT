# input: [1,1,2,3,3]
# output: [1,2,3]
def removeDup(ls):
    result=[]
    for i in ls:
        if i not in result:
            result.append(i)
    return result


inp=[1,1,2,3,3]
res=removeDup(inp)
print(res)