# Move all the empty packets to the end of the list
def Packets(n):
    #length=len(n)
    count=0
    res=[]
    for i in n:
        if(i==0):
          count = count+1
        else:
            res.append(i)
    for i in range(0,count,+1):
        res.append(0)
        
    print(res)
    
    
Packets([4,5,0,1,9,0,5,0])
Packets([1,0,0,8,6,0,3,0,0,0])