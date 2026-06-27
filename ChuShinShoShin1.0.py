# needed for time Also needed for serial coms
import time

#needed for simplified data classes
from dataclasses import dataclass

#Zulu time library install with 'pip3 install zulu --break-system-packages'
import zulu
#Time shifting so that the state machine can shift time
from datetime import datetime, timezone, timedelta

# to copy classes without making them the same using __deepcopy__
import copy

#TIMER CODE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
class TimeStamp:
    def __init__(self, year, month, day, hour, minute, second, millisecond):
        self.year = year
        self.month = month 
        self.day = day 
        self.hour = hour
        self.minute = minute
        self.second = second 
        self.millisecond = millisecond
    def __str__(self):
        return f'{self.year}-{self.month:02d}-{self.day:02d}T{self.hour:02d}:{self.minute:02d}:{self.second:02d}.{self.millisecond:03d}Z'

@dataclass(order=True)
class MyTime:
    dt:zulu.Zulu

    def __str__(self):
        dt = self.dt.datetime
        ms = dt.microsecond // 1000 #define ms first
        return f"{self.dt:%Y-%m-%dT%H:%M:%S}.{ms:03d}Z"

    def shift(self, **kwargs):
        return MyTime(self.dt.shift(**kwargs))

    def iso(self):
        return self.dt.datetime.isoformat(timespec='milliseconds').replace('+00:00','Z')


def ShiftTime(ContTime, MoveTime):
    #takes a MyTime variable, and another TimeStamp variable and adds the
    # Hours, Minutes, Seconds, and Milliseconds
    #YOU CANNOT ADD YEARS MONTHS OR DAYS    
    #The Second TimeStamp variable is usually a change in time
    #The Final MyTime Variable is returned
    TimeShifted = MyTime(dt=zulu.now())
    TimeShifted = ContTime.shift (hours=MoveTime.hour, minutes=MoveTime.minute, seconds=MoveTime.second)
    return TimeShifted

#Intervals are TimeStamp because they are NOT times, just containers
#Intervals FORMAT     (Y, M, D, H, M, S, M)
Interval_A = TimeStamp(0, 0, 0, 0, 0, 1, 0)
Interval_B = TimeStamp(0, 0, 0, 0, 1, 3, 0)
Interval_C = TimeStamp(0, 0, 0, 0, 1, 6, 0)
Interval_D = TimeStamp(0, 0, 0, 0, 1, 7, 0)
Interval_E = TimeStamp(0, 0, 0, 0, 1, 9, 0)
Interval_F = TimeStamp(0, 0, 0, 0, 1, 23, 0)

def GroundHogDay():
    #Define local vars
    #        Fill current Zulutime in MinNow
    MinNow = MyTime(dt=zulu.now())
    
    #NEXT create new time variables      
    next_A  = MyTime(dt=zulu.now())
    next_B  = MyTime(dt=zulu.now())
    next_C  = MyTime(dt=zulu.now())
    next_D  = MyTime(dt=zulu.now())
    next_E  = MyTime(dt=zulu.now())
    next_F  = MyTime(dt=zulu.now())

    #After timer and counter defn, define loop variables for data
    next_A = ShiftTime(MinNow, Interval_A) 
    next_B = ShiftTime(MinNow, Interval_B)
    next_C = ShiftTime(MinNow, Interval_C)
    next_D = ShiftTime(MinNow, Interval_D)
    next_E = ShiftTime(MinNow, Interval_E)
    next_F = ShiftTime(MinNow, Interval_F)
    
    """while loop everlasting"""
    while 1==1:
        MinNow = MyTime(dt=zulu.now())

        if MinNow >= next_A:                 #check for new sec
            #print ("minow in")
            print (MinNow)
            #print (f"D{MinNow.D:02d} {MinNow.h:02d}:{MinNow.m:02d}:{MinNow.s:02d}:{ccm:05d}")
            next_A = ShiftTime(MinNow, Interval_A) 
            
        if MinNow >= next_B: 
            print (MinNow)
            print ("EVENT B")
            next_B = ShiftTime(MinNow, Interval_B) 
         
        if MinNow >= next_C: 
            print (MinNow)
            print ("EVENT C")
            next_C = ShiftTime(MinNow, Interval_C) 
                  
        if MinNow >= next_D: 
            print (MinNow)
            print ("EVENT D")
            next_D = ShiftTime(MinNow, Interval_D) 
                  
        if MinNow >= next_E: 
            print (MinNow)
            print ("EVENT E")
            next_E = ShiftTime(MinNow, Interval_E) 
                  
        if MinNow >= next_F: 
            print (MinNow)
            print ("EVENT F")
            next_F = ShiftTime(MinNow, Interval_F) 

        time.sleep(0.1)
GroundHogDay()
