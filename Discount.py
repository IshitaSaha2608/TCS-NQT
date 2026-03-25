def Amount(n):
    amt=0
    if n<1000:
        amt=0.95*n
    elif n>=1000 and n<5000:
        amt=0.9*n
    else:
        amt=0.85*n
    print(f"{amt:.2f}")
Amount(800)
Amount(2000)