import typing
import paho.mqtt.client as mqtt
import re
import time
import requests
from statistics import mean
from collections import defaultdict

ThingSpeakURL = 'https://api.thingspeak.com/update'
ThingSpeakPARAMS = {'api_key':'EL566S22HNRBYFVV', 'field1': '', 'field2': '', 'field3': '' }

translateFieldNames = {'green': 'field1', 'blue' : 'field2', 'black' : 'field3', 'white' : 'field4' }

def on_connect(client, userdata, flags, rc):
        print("Connected with result code "+str(rc))
        client.subscribe("vm/temp/#")

        
def on_message(client, userdata, msg):
        tot = msg.topic+" "+str(msg.payload)
        print(tot)
        m = re.match(r"vm\/temp\/(\w+)\/(\w+)\s+b\'([\d.]+)\'", tot)
        if m != None:
            add_reading(m.group(1), m.group(2), m.group(3))


def add_reading(sensorgroup: str, sensorid: str, sensorvalue: str) -> None:
    if '_' not in sensorid:
        readings[sensorgroup].append(float(sensorvalue))


def collect_readings():
    sums = {}
    for key, value in readings.items():
        mv = mean(value)
        sums[key] = mv if len(value) > 1 else ''
        readings[key] = [mv]
    
    for key in sums.keys():
        ThingSpeakPARAMS[translateFieldNames[key]] = str(sums[key])

    try:
        resp = requests.get(url = ThingSpeakURL, params = ThingSpeakPARAMS)
        print(resp.url)
        print(f"status = {resp.status_code} ")
    except:
        print("exception: requests.get => ", sys.exc_info()[0])


    
def broadcast_readings(client):
    for key, value in readings.items():
        client.publish(f"vm/broadcast/temp/{key}",str(value[0]))


readings = defaultdict(lambda: [])

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("192.168.1.117", 1883, 60)
#client.loop_forever()
client.loop_start()
while True:
    time.sleep(600)
    collect_readings()
    broadcast_readings(client)

