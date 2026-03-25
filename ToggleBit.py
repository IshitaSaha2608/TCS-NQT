# Toggle the bits of a number and return the decimal value of the result
def Toggle(n):
    binary= bin(n)[2:] # ob is removed and as slicer is used so it is automatically converting to string
    result=""
    for i in binary:
        if i =='1':
            result+='0'
        elif i=='0':
            result+='1'
    dec= int(result,2)
    print(dec)
Toggle(10)
Toggle(15)