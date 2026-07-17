import TimerClasses
from TimerClasses import TimeStamp, MyTime, ShiftTime
import time

import SensorFile
import Lights
import CamFill
import DATAclass
from DATAclass import DataPacket, TimeStamp, LightPacket, LightState, Photon, LightingPlan

#Intervals are TimeStamp because they are NOT times, just containers
#Intervals FORMAT     (Y, M, D, H, M, S, M)
Interval_A = TimeStamp(0, 0, 0, 0, 0, 1, 0)
Interval_B = TimeStamp(0, 0, 0, 0, 1, 3, 0)
Interval_C = TimeStamp(0, 0, 0, 0, 1, 6, 0)
Interval_D = TimeStamp(0, 0, 0, 0, 1, 7, 0)
Interval_E = TimeStamp(0, 0, 0, 0, 1, 9, 0)
Interval_F = TimeStamp(0, 0, 0, 0, 1, 23, 0)

def GroundHogDay():
    #Initialize Main Class
    IdentityDisc = DataPacket()

    #Fill Main Class
    ReadSettingsFile(IdentityDisc)
    ReadColorsFile(IdentityDisc)
    
    #Define local vars
    MinNow = MyTime()

    next_A  = MyTime()
    next_B  = MyTime()
    next_C  = MyTime()
    next_D  = MyTime()
    next_E  = MyTime()
    next_F  = MyTime()

    #After timer and counter defn, define loop variables for data
    next_A = ShiftTime(MinNow, Interval_A) 
    next_B = ShiftTime(MinNow, Interval_B)
    next_C = ShiftTime(MinNow, Interval_C)
    next_D = ShiftTime(MinNow, Interval_D)
    next_E = ShiftTime(MinNow, Interval_E)
    next_F = ShiftTime(MinNow, Interval_F)
    
    """while loop everlasting"""
    while 1==1:
        MinNow.update()

        if MinNow >= next_A:                 #check for new sec
            #print ("minow in")
            print (MinNow)
            #print (f"D{MinNow.D:02d} {MinNow.h:02d}:{MinNow.m:02d}:{MinNow.s:02d}:{ccm:05d}")
            next_A = ShiftTime(MinNow, Interval_A) 
            
        if MinNow >= next_B: 
            ReadSensors(IdentityDisc)                        #Read Sensors
            next_B = ShiftTime(MinNow, Interval_B) 
         
        if MinNow >= next_C: 
            ReadSettingsFile(IdentityDisc)                   #Read Settings File
            ReadColorsFile(IdentityDisc)                     #Read Colors File
            next_C = ShiftTime(MinNow, Interval_C) 
                  
        if MinNow >= next_D: 
            TakePicture(IdentityDisc)                        #Take a picture
            SendFileToAWS(IdentityDisc)                      #Send it to AWS
            next_D = ShiftTime(MinNow, Interval_D) 
                  
        if MinNow >= next_E: 
            SendAPIdata(IdentityDisc)                        #Send Experiment Data to API
            next_E = ShiftTime(MinNow, Interval_E) 
                  
        if MinNow >= next_F: 
            print (MinNow)
            print ("EVENT F")
            next_F = ShiftTime(MinNow, Interval_F) 
        

        #Lighting Timing
        CheckPhoton(
            IdentityDisc.MakeItLit.Photon1
        )

        CheckPhoton(
            IdentityDisc.MakeItLit.Photon2
        )

        CheckPhoton(
            IdentityDisc.MakeItLit.Photon3
        )

        time.sleep(1)
GroundHogDay()
