# sum of cubes in a range
def cubesum(a,b):
    ls=[]
    for i in range(a,b+1,+1):
        cube= i**3
        ls.append(cube)
    result= sum(ls)
    print(result)
cubesum(4,9)