# sum of GP series
def GP(a,r,n):
    sum=0
    for i in range(0,n,+1):
        sum= sum+ a
        a=a*r
    print(sum)
GP(1,0.5,3)
GP(3,5,2)