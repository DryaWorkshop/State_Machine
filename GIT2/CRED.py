#needed for simplified data classes
from dataclasses import dataclass

import os
import time
import TimerClasses
from TimerClasses import TimeStamp, MyTime, ShiftTime
import boto3
from botocore.exceptions import ClientError
from datetime import datetime
import requests



#Start DATA Class Defn!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

def ReadCreds(Data_Obj: DataPacket):

    @dataclass
    class Cred:
        serial_number: str
        secret: str

    cred_1 = Cred("", "")

    #make path
    path = os.path.join("/home", Data_Obj.userID, data_Obj.CredFilePath, 
                                            Data_Obj.CredFile)

    #read creds from file
    with open(path) as credfile:
        cred = credfile.read().strip()

    #split serial and secret from file
    serial_number, secret = cred.split(':')

    #create a tuple with creds
    Data_Obj.CredAuth = (serial_number, secret)

    print (Data_Obj.CredAuth)
