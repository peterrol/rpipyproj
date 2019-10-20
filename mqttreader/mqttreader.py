import typing
import paho.mqtt.client as mqtt
import re
import time
import requests
from statistics import mean
from collections import defaultdict

ThingSpeakURL = 'https://api.thingspeak.com/update'
ThingSpeakPARAMS = {'api_key':'LEUI845CYX2T0BL1', 'field1': '', 'field2': ''}

translateFieldNames = {'yellow': 'field1', 'black' : 'field2' }

def on_connect(client, userdata, flags, rc):
        print("Connected with result code "+str(rc))
        client.subscribe("catalina/temp/#")
        
def on_message(client, userdata, msg):
        tot = msg.topic+" "+str(msg.payload)
        print(tot)
        m = re.match(r"catalina\/temp\/(\w+)\/(\w+)\s+b\'([\d.]+)\'", tot)
        if m != None:
            add_reading(m.group(1), m.group(2), m.group(3))
            #print(m.group(1))
            #print(m.group(2))
            #print(m.group(3))
            
            
def add_reading(sensorgroup: str, sensorid: str, sensorvalue: str) -> None:
    readings[sensorgroup].append(float(sensorvalue))

def collect_readings():
    sums = {}
    for key, value in readings.items():
        mv = mean(value)
        sums[key] = mv
        readings[key] = [mv]
    
    for key in sums.keys():
        ThingSpeakPARAMS[translateFieldNames[key]] = sums[key]

    requests.get(url = ThingSpeakURL, params = ThingSpeakPARAMS)
    


readings = defaultdict(lambda: [])

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("192.168.1.123", 1883, 60)
#client.loop_forever()
client.loop_start()
while True:
    time.sleep(600)
    collect_readings()

