#SCD30 sensor Code Start!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

def SCDfill(info):
    info.CO2 = scd.CO2
    info.temperature = scd.temperature
    info.humidity = scd.relative_humidity
    return info

#END SCD30 CODE~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

