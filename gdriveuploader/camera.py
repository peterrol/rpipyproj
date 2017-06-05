from picamera.array import PiRGBArray
from picamera import PiCamera
import time
import datetime
import cv2
import numpy as np

avgimg = None

# initialize the camera and grab a reference to the raw camera capture
with PiCamera() as camera:
    camera.resolution = camera.resolution = (2*1024, 2*768)

    count = 0
    while(True):
        rawCapture = PiRGBArray(camera)
        time.sleep(1)

        camera.capture(rawCapture, format="bgr")
        image = rawCapture.array

        if avgimg is None:
            avgimg = image.copy().astype("float")
            frame_delta = None
            sorted_delta = None
        else:
            cv2.accumulateWeighted(image, avgimg, 0.4)
            frame_delta = cv2.absdiff(image, cv2.convertScaleAbs(avgimg))
            sorted_delta = np.sort(frame_delta.flatten())     

        # Don't save images on weekends and only between 05-13 weekdays
        #
        tm = time.localtime()
        if tm.tm_wday > 4 or not (9 < tm.tm_hour < 12):
            time.sleep(60)
            continue

        avgmax = np.mean(sorted_delta[-6:-1]) if sorted_delta is not None else 0
        avgmean =  np.mean(frame_delta) if frame_delta is not None else 0

        if avgmax > 100 and avgmean > 1 or frame_delta is None:
            count += 1
            datestring = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
            file_name = 'image%s_max%d_mn%d.jpg' % (datestring, avgmax, (avgmean * 100))

            dir_path = '/dev/shm/test1/'
        
            print('saving: ' + dir_path + file_name)
            cv2.imwrite(dir_path + file_name, image)
            rawCapture.truncate(0)
 
            if count > 25:
               break 





