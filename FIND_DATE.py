import calendar
date = int(input("enter date here:"))
while date > 31 or date == 0:
    print(f"the given {date}\tdate is not valid \n enter the correct date")
    date = int(input("enter date here:"))
no_name ={"jan":1,"feb":2,"mar":3,"apr":4,"may":5,"jun":6,"jul":7,"aug":8,"sep":9,"oct":10,"nov":11,"dec":12}
month = input("enter the month :").lower()   
try:
    month = int(month)
    while month > 12 or month == 0:
        print(f"the given {month}\tmonth is not valid \n enter the correct month")
        month = int(input("enter month here:"))
except ValueError:
    pass
if month in no_name:
    month = no_name[month]
year = int(input("enter the year :"))
days = ["sunday","monday","tuesday","wednesday","thursday","friday","saturday"]
def corrected_day(c):
    if c == 100 or c == 500:
        return 5
    elif c == 200 or c == 600: 
        return 3
    elif c == 300 or c == 700:
        return 1
    elif c == 400 or c == 800:
        return 0       
months = {1:3,
          2:0,
          3:3,
          4:2,
          5:3,
          6:2,
          7:3,
          8:3,
          9:2,
          10:3,
          11:2,
          12:3}
weeks = {0:"sunday",1:"monday",2:"tuesday",3:"wednesday",4:"thursday",5:"friday",6:"saturday"}
if year%4==0:
    months.update({2:1})
def splitter(a):
    print(months)
    if a>1600:
        x = 1600
        if a < 1752:
            print("we sincerely apologize for the inconvenience. unfortunately, the GREGORIAN CALENDAR is not available for the year below 1752")
            print(f"there is no calendar data available on the year {a}")
            exit()
        l1 =[]
        for i in range(1,month):
            l1.append(months[i])
        count = 0
        for i in l1:
            count+=i
        b=a-x
        c=(b//100)*100
        d=b-c
        d1=d-1
        d2=(d1//4)*2
        d3= d1-(d1//4)
        f = corrected_day(c)
        odd_day=0+f+d2+d3+count+date
        day_of_week = odd_day%7
        print(f"DAY : {weeks[day_of_week]}")
        print("calendar below:")
        month_calendar = calendar.month(year,month)
        print(month_calendar)
    elif a<1600:
         print("we sincerely apologize for the inconvenience. unfortunately, the GREGORIAN CALENDAR is not available for the year below 1752")
splitter(year)

        


    
    
    
    
