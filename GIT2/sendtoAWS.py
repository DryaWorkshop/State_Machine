import os
import time
import TimerClasses
from TimerClasses import TimeStamp, MyTime, ShiftTime
import boto3
from botocore.exceptions import ClientError
from datetime import datetime
import requests 

def SendFileToAWS(Data_Obj: DataPacket):
    # filename is:
    path = os.path.join("/home", Data_Obj.userID, Data_Obj.DataPath)
    PicFilePath = os.path.join (path, Data_Obj.picfilename)

    # Let's use Amazon S3
    s3_client = boto3.client('s3')

    try:
        response = s3_client.upload_file(PicFilePath,
                            Data_Obj.Boto3Bucket,"pub/"+ Data_Obj.picfilename)
        print("True")
    except ClientError as e:
        print("False")

#SendFileToAWS(FileJustWritten)


