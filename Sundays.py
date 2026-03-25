# Given a start day and a number of days, count the number of Sundays in the given number of days.
def Sundays( startDay, Days):
    week={ "monday":6, "tuesday":5, "wednesday":4, "thursday":3, "friday":2, "saturday":1, "sunday":0}
    left_Days= Days - week[startDay]
    if left_Days >=1:
        count=1
    else:
        count=0
    remdays= left_Days//7
    count+=remdays
    print(count)
    
startday=input()
days=int(input("Number of days: "))
Sundays(startday,days)