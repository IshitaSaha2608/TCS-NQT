# A parking lot has a total of 200 vehicles. The total number of wheels in the parking lot is 540. How many two-wheelers and four-wheelers are there in the parking lot?
def NumberOfCars(TV, TW):
    FourWheel= TV*4
    LessWheel= FourWheel-TW
    TwoWheelers= LessWheel//2
    FourWheelers= TV-TwoWheelers
    print("Two wheelers: ", TwoWheelers)
    print("Four wheelers: ", FourWheelers)

NumberOfCars(200,540)