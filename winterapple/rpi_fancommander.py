import typing
import paho.mqtt.client as mqtt
import smbus 
import re
import time


def on_connect(client, userdata, flags, rc)  -> None:
        print("Connected with result code "+str(rc))
        client.subscribe("vm/fancommand/#")


# vm/fancommand/onoff/0/0/0
# vm/fancommand/temp/20/3/0 => 20 degrees, fan speed = 3
# vm/fancommand/temp/17/2/0 => 17 degrees, fan speed = 2
def on_message(client, userdata: str, msg: str) -> None:
        tot = msg.topic+" "+str(msg.payload)
        print(tot)
        m = re.match(r"vm\/fancommand\/(\w+)\/(\d+)\/(\d+)\/(\d+)", tot)
        if m != None:
            command = 0
            if m.group(1) == 'onoff':
                command = 1 
            elif m.group(1) == 'temp':
                command = 2
            params = [ int(m.group(2)), int(m.group(3)), int (m.group(4))]
            if command > 0:
                send_fan_command(command, params)
            


def send_fan_command(command, params) -> None:
    print(f'command {command}, params {params}')
    bus.write_i2c_block_data(0x44, command, params) 
    print(f'done')

bus = smbus.SMBus(1)  

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("192.168.1.117", 1883, 60)
client.loop_start()

while True:
    time.sleep(500)
    
    