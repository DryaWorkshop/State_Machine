#CamFill Code Start!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
import DATAclass
from DATAclass import DataPacket

info = DataPacket()


def CamFill(info):
    import os
    import board
    from picamera2 import Picamera2
    import time

    # Define the directory where you want to save the image
    #save_directory = os.path.join ("/home", progSettings.user, "python/NEW/Pictures" os.makedirs(save_directory, exist_ok=True) #Create directory if it isn't there
    # Initialize the camera
    picam2 = Picamera2()

    # Configure the camera (Optional, adjust resolution format, etc)
    camera_config = picam2.create_still_configuration(main={"size": (1920, 1080)})
    picam2.configure(camera_config)

    # Start the camera and preview (Optional)
    # picam2.start_preview()
    picam2.start()

    # Wait for the camera to stabilize
    time.sleep(2)

    # Define the full file path
    save_directory = "/home/mil/python/EXPpics"
    FILEZ = info.pictimestamp + "image.jpg"
    info.picfilename = os.path.join(save_directory, FILEZ)

    # Capture and save the image
    picam2.capture_file(info.picfilename)

    # Stop the camera
    picam2.stop_preview()
    picam2.stop()

    # print(f"Image saved to {filename}")
    return info

# END CamFill code~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

info = CamFill(info)

