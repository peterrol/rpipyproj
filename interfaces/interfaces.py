
import smbus
import time

def setup_hb1750(bus):
    pass

def prepare_read_hb1750(bus):
    bus.write_byte(0x23, 0x10)

def read_hb1750(bus):
    d = bus.read_i2c_block_data(0x23, 2)[:2]
    return (d[0] << 8) + d[1]

def setup():
    pass

def prepare_read(bus):
    prepare_read_hb1750(bus)

def read(bus):
    v = read_hb1750(bus)
    v = v * 10/12
    print('hb1750 %s' % v)


def one_reading():
    prepare_read(bus)
    time.sleep(1)
    read(bus)

bus = smbus.SMBus(1)



