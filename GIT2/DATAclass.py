import zulu
import TimerClasses
from TimerClasses import TimeStamp, MyTime, ShiftTime
import time

#for Photon, we need to manage the states cleanly, so we import Enum
from enum import Enum

"""
Lighting System Architecture

Datapacket
    LightingPlan
        Photon1 (Photon)
        Photon2 (Photon)
        Photon3 (Photon)

Photon
    LightPacket
    LightState
    NextTime

The State Machine selects which Photon is active.
Photon manages light state and timing.
The light driver displays the current LightPacket.
"""

#Start DATA Class Defn!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
'''#@dataclass
class Cred:
    serial_number: str
    secret: str

cred_1 = Cred("", "")
'''
#Data to send to experiment
#insert this info in loop definitions section. move out of here
#@dataclass

class DataPacket:
    def __init__(
        self,
        hwid: str = "",
        hwserialnumber: str = "",
        hwsecret: str = "",
        hwtype: str = "",
        hwcreation: str = "",
        hwavailable: str = "",
        hwmacaddress: str = "",
        vid: str = "",
        vname: str = "",
        vdesc: str = "",
        vkey: str = "",
        type_: str = "",
        temperature: float = 0,
        humidity: float = 0,
        CO2: float = 0,
        lux: float = 0,
        pictimestamp: str = "",
        picfilename: str = "",
        picimageurl: str = "",
        userID: str = "",
        DataPath: str = "/Exp/Pics",
        Boto3Bucket: str = "",
        LightPath: str = "/Exp/Light",
        LightCurrentData: dict[str, str] = {}
        LightNewData: dict[str, str] = {}       
        SettingsPath: str = "/Exp/Settings"
        SettingsCurrentData: dict[str, str] = {}
        SettingsNewData: dict[str, str] = {}       
        CredFile: str = "",
        CredFilePath: str = "/Exp/Creds",
        CredAuth: tuple[str, str] = ("","")
):
            self.hwid = hwid
            self.hwserialnumber =  hwserialnumber
            self.hwsecret =  hwsecret
            self.hwtype =  hwtype
            self.hwcreation = hwcreation
            self.hwavailable = hwavailable
            self.hwmacaddress = hwmacaddress
            self.vid = vid
            self.vname =  vname
            self.vdesc = vdesc
            self.vkey =  vkey
            self.type_ = type_
            self.time1 =  MyTime()
            self.time2 =  MyTime()
            self.temperature = temperature
            self.humidity = humidity
            self.CO2 = CO2
            self.lux = lux
            self.pictimestamp = pictimestamp
            self.picfilename = picfilename
            self.picimageurl = picimageurl
            self.userID = userID
            self.DataPath = DataPath
            self.Boto3Bucket = Boto3Bucket
            self.LightPath = LightPath
            self.LightCurrentData = LightCurrentData
            self.LightNewData = LightNewData
            self.MakeItLit = LightingPlan()
            self.SettingsPath = SettingsPath
            self.SettingsCurrentData = SettingsCurrentData
            self.SettingsNewData = SettingsNewData
            self.CredFile = CredFile
            self.CredFilePath = CredFilePath

    def update_time(self):
        self.Time1.update()
        self.Time2.update()
    def update_picfilename(self):
        #get a time stamp
        self.update_time()
        
        self.pictimestamp = self.Time1.fixedstr()

        #build filename
        self.picfilename = self.pictimestamp + ".jpg"
 




    def FillSend(self):
        print(f"temp {self.temperature}")
        print(f"hum {self.humidity}")
        print(f"CO2 {self.CO2}")
        print(f"lux {self.lux}")
  



#End DATA Class Defn~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

#Start Light classes define TimeStamp first~~~~~~~~~~~~~~~~~~~~~~~~~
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

#Intervals are TimeStamp because they are NOT times, just containers
#Intervals FORMAT       (Y, M, D, H, M, S, M)
Interval_ON = TimeStamp (0, 0, 0, 0, 0, 0, 0)
Interval_OFF = TimeStamp(0, 0, 0, 0, 0, 0, 0)



class LightPacket:
    def __init__(
        self,
        R:int = 255,
        G:int = 255,
        B:int = 255,
        Intensity:int = 0.5,
        Pattern:int = 5,
        On:int = 8,
        Off:int = 16,
        PatternNum:int = 1
    )
        self.R = R
        self.G = G
        self.B = B
        self.Intensity = Intensity
        self.Pattern = Pattern
        Self.On = On
        Self.Off = Off
        self.PatternNum = PatternNum
    def LoadDict(self, data):
        self.R = int(data["R"])    
        self.G = int(data["G"])    
        self.B = int(data["B"])    
        self.Intensity = int(data["Intensity"])    
        self.Pattern = int(data["Pattern"])    
        self.On = int(data["On"])    
        self.Off = int(data["Off"])    
        self.PatternNum = int(data["PatternNum"])    

class LightState(Enum):
    OFF = 0
    ON = 1

class Photon(self):
    """
    Photon represents one complete lighting program.

    contents:
        Pattern:
            Light packet containing color, intensity,
            on/off intervals, and display pattern.
        State:
            Current ON/OFF state of the lighting program.
        NextTime:
            Timestamp indicating when the next state
            transition should occur.
    A Photon is used by the state machine to manage
    autonomous light behavior.
    """
    def __init__(Self)
        self.PATTERN = LightPacket()
        self.switch = LightState() 
        self.NEXTTIME = MyTime()

class LightingPlan(Self):
    """
    Collection of lighting programs.
    Photon1:
        Primary lighting profile
    Photon2:
        Secondary lighting profile
    Photon3:
        Alternate lighting profile
    The Active profile is selected in the State Machine
    """
    def __init__(self)
        self.Photon1 = Photon()
        self.Photon2 = Photon()
        self.Photon3 = Photon()
