import random
import time
def grt(start, end):
    print("Printing random date between", start,"and", end)
    rg=random.random()
    dateFormat='%m/%d/%Y'
    startTime=time.mktime(time.strptime(start, dateFormat))
    endTime=time.mktime(time.strptime(end, dateFormat))
    randTime=startTime+rg*(endTime-startTime)
    randDate=time.strftime(dateFormat,time.localtime(randTime))
    return randDate
x=input("Enter a date: ")
y=input("Enter another date: ")
print("Random date = ", grt(x,y))