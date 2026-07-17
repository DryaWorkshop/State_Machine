import zulu
import TimerClasses
import DATAclass
from DATAclass import DataPacket, TimeStamp, LightPacket

# SPDX-FileCopyrightText: 2020 Melissa LeBlanc-Williams, written for Adafruit Industries
# SPDX-License-Identifier: MIT
#the pixel pin for SPI is the MOSI pin or the physical PIN 19
#need to define colors in a var
#need to have a variable with colour/intensity etc passed from call
    
import board
# spi allows you to change lights without using sudo. Very nice~!
import neopixel_spi
    
from adafruit_pixel_framebuf import PixelFramebuffer
    
    
#the pixel pin for SPI is the MOSI pin or the physical PIN 19
    
    
def ColorHex(r,g,b):
    return (r << 16) | (g << 8) | b

pixel_pin = board.D19
pixel_width = 8
pixel_height = 8
    
pixels = neopixel_spi.NeoPixel_SPI(
        board.SPI(),
        pixel_width * pixel_height,
        brightness=Photon.Intensity,     #0.10
        auto_write=False
    )
    
pixel_framebuf = PixelFramebuffer(
        pixels,
        pixel_width,
        pixel_height,
        reverse_x=True,
        alternating=False,
    )
 
#Start Lights Function!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
def LEDFrameBuffSPI(Photon: LightPacket):
    
    def FillRedLeft():
        #red left rectangle filled
        r =Photon.R       #255
        g =Photon.G       #0
        b =Photon.B       #0
        rgb = ColorHex(r, g, b)
        pixel_framebuf.fill_rect(0, 0, 4, 7, rgb)

    def FillYellowRight():
        #Yellow right rectangle filled
        r =Photon.R       #255
        g =Photon.G       #255 
        b =Photon.B       #0
        rgb = ColorHex(r, g, b)
        pixel_framebuf.fill_rect(4, 0, 7, 7, rgb)
    
    def BlueRectangle():
        #Blue outline
        r =Photon.R       #0
        g =Photon.G       #0
        b =Photon.B       #255
        rgb = ColorHex(r, g, b)
        pixel_framebuf.rect(0, 0, 8, 8, rgb)

    def RectangleFilled():
        #Fill White
        r = Photon.R       #255
        g = Photon.G       #255
        b = Photon.B       #255
        rgb = ColorHex(r, g, b)
        pixel_framebuf.fill_rect(0, 0, 7, 7, rgb)

        pixel_framebuf.display()
    def TurnOutLights():
        #Lights out!
        r = 0
        g = 0
        b = 0
        rgb = ColorHex(r, g, b)
        pixel_framebuf.fill_rect(0, 0, 7, 7, rgb)

        pixel_framebuf.display()
 
    def SendPattern(int: cmd):
        match cmd:
            case "1":
                FillRedLeft()
            case "2":
                FillYellowRight()
            case "3":
                BlueRectangle()
            case "4":
                RectangleFilled()
            case "5":
                TurnOutLights()


LEDFrameBuffSPI.RectangleFilled()
LEDFrameBuffSPI()

#END LED CODE~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#lights code is momentary, and not on all the time
#Sensor code must be thought out carefully. It must continually load
#Perhaps load it on the everlasting loop refresh each second or each minute
#Fill the variables.
#Maybe I can still make it a function call????
#Not sure.
#For completeness, this is my code from the previous file on MIL
#Maybe just put required variables as global, and just put the calls
#to fill vars in the function and get rid of loops. Use loop in everlasting
#to loop
#It might be a good idea to label i2c pins as global
#Then just use functions to fill arrays or just do it straight in normal code
#I think it would be more benificial if I could use function calls instead of
#convoluted code inside the main function #TooMuchWrappingText!!!!!!!

def FillRedLeft(Photon: LightPacket):
    #red left rectangle filled
    r =Photon.R       #255
    g =Photon.G       #0
    b =Photon.B       #0
    rgb = ColorHex(r, g, b)
    pixel_framebuf.fill_rect(0, 0, 4, 7, rgb)
    pixel_framebuf.display()

def FillYellowRight(Photon: LightPacket):
    #Yellow right rectangle filled
    r =Photon.R       #255
    g =Photon.G       #255 
    b =Photon.B       #0
    rgb = ColorHex(r, g, b)
    pixel_framebuf.fill_rect(4, 0, 7, 7, rgb)
    pixel_framebuf.display()

def BlueRectangle(Photon: LightPacket):
    #Blue outline
    r =Photon.R       #0
    g =Photon.G       #0
    b =Photon.B       #255
    rgb = ColorHex(r, g, b)
    pixel_framebuf.rect(0, 0, 8, 8, rgb)
    pixel_framebuf.display()

def RectangleFilled(Photon: LightPacket):
    #Fill White
    r = Photon.R       #255
    g = Photon.G       #255
    b = Photon.B       #255
    rgb = ColorHex(r, g, b)
    pixel_framebuf.fill_rect(0, 0, 7, 7, rgb)
    pixel_framebuf.display()

def TurnOutLights(Photon: LightPacket):
    #Lights out!
    r = 0
    g = 0
    b = 0
    rgb = ColorHex(r, g, b)
    pixel_framebuf.fill_rect(0, 0, 7, 7, rgb)
    pixel_framebuf.display()

def CheckPhoton(Photon):

    now = MyTime()

    #Not Time Yet
    
    if now < photon.NEXTTIME:
        return

    # ----- ON -> OFF -----

    if photon.switch == LightState.ON:

        TurnOutLights()

        Photon.switch = LightState.OFF

        Photon.NEXTTIME = ShiftTime(
            now,
            photon.PATTERN.Off
        )

    # ----- OFF -> ON -----

    else:

        LEDFrameBuffSPI(
            photon.PATTERN
        )

        Photon.switch = LightState.ON
    
        photon.NEXTTIME = ShiftTime(
            now,
            photon.PATTERN.On
        )
