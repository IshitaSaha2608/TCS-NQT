# value of product 5244
# price of product 160[5*2*4*4]
def Price(val):
    inp=str(val)
    price=1
    for i in inp:
        price= price*int(i)
    print(price)

Price(5244)

# without using multiplication operator
def Price(val):
    inp = str(val)
    price = 1
    
    for i in inp:
        digit = int(i)
        
        # Handle zero: the product will immediately become 0
        if digit == 0:
            price = 0
            break
            
        # Instead of price = price * digit, we add 'price' to itself 'digit' times
        new_price = 0
        for _ in range(digit):
            new_price += price
        
        price = new_price
        
    print(price)

Price(5244) # Output: 160
