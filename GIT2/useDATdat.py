from DATAclass import DataPacket

DataDisc = DataPacket(temperature = 23, lux = 1021, CO2 = 10, humidity = 75)
DataDisc.FillSend()

#This now works. It takes the class from DATAclass.py and brings it here to
#good use! It also PARTIALLY inits the dataclass! very useable!!!
