import os

#to get user name
import getpass



#read credentials for sending data to experiment
def ReadCredsFile():
    """make CREDdata_dict"""
    CREDSFILE = HomePath + PythonPath + "creds.csv"
    with open(CREDSFILE) as credfile:
        reader = csv.DictReader(credfile)
        CREDdata_objdict = [row for row in reader]
    """Fill cred_1"""
    CredDataObjDict = CREDdata_objdict[0].values()

    CredDataDict = CREDdata_objdict[0]

    cred_1.serial_number = CredDataDict.get('serial number')
    cred_1.secret = CredDataDict.get(' secret')

#Read from color.csv and put info into color variables
def ReadColorsFile(Data_Obj: DataPacket):
    COLORFILE = os.path.join ("/home", Data_Obj.UserID,
                                     Data_Obj.LightPath, "color.csv")
    with open(COLORFILE) as csvfile:
        reader = csv.DictReader(csvfile)
        ledDataObjDict = [row for row in reader]
    #Fill Data_Obj with the new library, then compare
    #the current library to the new and return if it

    if LedDataObjDict == Data_Obj.LightCurrentData:
        return  # When the Data is the same, leave the function 
    # When you have new data, make current data new file
    Data_Obj.LightCurrentData = LedDataObjDict

    Plan = Data_Obj.MakeItLit

    """Fill led_1 and led_2 and led_3"""
    """     Fill led_1"""
    Plan.Photon1.PATTERN.LoadDict(ledDataObjDict[0])

    """      Fill led_2"""
    Plan.Photon2.PATTERN.LoadDict(ledDataObjDict[1])

    """      Fill led_3"""  
    Plan.Photon3.PATTERN.LoadDict(ledDataObjDict[2])


ReadCredsFile()
ReadColorsFile()


#Read from Settings.csv and put info into settings
#gets username from os, uses ~/Exp/Settings/Settings.csv as a file name
#but ~ is the actual /home/user
def ReadSettingsFile(IdentityDisc: DataPacket):
    username = getpass.getuser()
    IdentityDisc.UserID = username
    SETTINGSFILE = os.path.join ("/home", IdentityDisc.UserID,
                                     "/Exp/Settings", "Settings.csv")
    with open(SETTINGSFILE) as csvfile:
        reader = csv.DictReader(csvfile)
        SetDataObjDict = [row for row in reader]

    if SetDataObjDict == IdentityDisc.SettingsCurrentData:
        return  # When the Data is the same, leave the function 
    # When you have new data, make current data new file
    IdentityDisc.SettingsCurrentData = SetDataObjDict

    """     Fill Settings"""
    Set1DataDict = SetDataObjDict[0]


    IdentityDisc.hwid = str (Set1DataDict.get('hwid'))
    IdentityDisc.hwserialnumber = str (Set1DataDict.get('hwserialnumber'))
    IdentityDisc.hwsecret = str (Set1DataDict.get('hwsecret'))
    IdentityDisc.hwtype = str (Set1DataDict.get('hwtype'))
    IdentityDisc.hwcreation = str (Set1DataDict.get('hwcreation'))
    IdentityDisc.hwavailable = str (Set1DataDict.get('hwavailable'))
    IdentityDisc.hwmacaddress = str (Set1DataDict.get('hwmacaddress'))
    IdentityDisc.vid = str (Set1DataDict.get('vid'))
    IdentityDisc.vname = str (Set1DataDict.get('vname'))
    IdentityDisc.vdesc = str (Set1DataDict.get('vdesc'))
    IdentityDisc.vkey = str (Set1DataDict.get('vkey'))
    IdentityDisc.type_ = str (Set1DataDict.get('type_'))
    IdentityDisc.DataPath = str (Set1DataDict.get('DataPath'))
    IdentityDisc.Boto3Bucket = str (Set1DataDict.get('Boto3Bucket'))
    IdentityDisc.LightPath = str (Set1DataDict.get('LightPath'))
    IdentityDisc.SettingsPath = str (Set1DataDict.get('SettingsPath'))
    IdentityDisc.CredFile = str (Set1DataDict.get('CredFile'))
    IdentityDisc.CredFilePath = str (Set1DataDict.get('CredFilePath'))
