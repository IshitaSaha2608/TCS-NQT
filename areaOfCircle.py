# area of circle from diameter
PI= 3.1416 #Gobal Variable

def AreaOfCircle(dia):
    rad = dia/2
    area = PI * (rad**2)
    print(round(area,5)) # rounding upto 5 decimal point
AreaOfCircle(3)
AreaOfCircle(2.5)