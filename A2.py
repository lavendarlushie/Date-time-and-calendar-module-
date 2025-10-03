import random
import time

def getRandom_Date(start_date,end_date):
    print("Printing random date between ",start_date," and ",end_date)
    randomGenerator=random.random()
    dateformat= '%m/%d/%Y'
    start_time=time.mktime(time.strptime(start_date,dateformat))
    end_time=time.mktime(time.strptime(end_date,dateformat))

    random_Time=start_time+randomGenerator*(end_time - start_time)
    random_Date=time.strftime(dateformat,time.localtime(random_Time))
    
    return random_Date

print("Random Date = ",getRandom_Date("1/1/2016","12/12/2018"))