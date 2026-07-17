import VEML7700
from VEML7700 import VEML7700fill

import SCD30
from SCD30 import SCDfill

#Load Sensor codes

def ReadSensors(info: DataPacket):
    info = SCDfill(info)
    info = VEML7700(info)
    return info

#End Sensor codes
