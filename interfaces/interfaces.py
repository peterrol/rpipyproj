
import smbus
import time


def setup_hb1750(bus):
    pass


def prepare_read_hb1750(bus):
    bus.write_byte(0x23, 0x10)


def read_hb1750(bus):
    d = bus.read_i2c_block_data(0x23, 2)[:2]
    return (d[0] << 8) + d[1]


def setup_bmp280(bus):
    pass


def prepare_read_bmp280(bus):
    bus.write_i2c_block_data(0x76, 0xf4, [0x25])


def read_bmp280(bus):
    d = bus.read_i2c_block_data(0x76, 0xf7, 6)
    p = d[0:3]
    t = d[3:6]
    return ((p[0] << 8) + p[1], (t[0] << 8) + t[1]) 


def setup_mcu6050(bus):
    bus.write_i2c_block_data(0x68,0x6b,[0x20]) 

def prepare_read_mcu6050(bus):
    pass

def read_mcu6050(bus):
    return bus.read_i2c_block_data(0x68, 0x41, 2)


def setup():
    setup_hb1750(bus)
    setup_bmp280(bus)
    setup_mcu6050(bus)


def prepare_read(bus):
    prepare_read_hb1750(bus)
    prepare_read_bmp280(bus)
    prepare_read_mcu6050(bus)


def read(bus):
    lx = read_hb1750(bus)
    lx = lx * 10/12
    print('hb1750 %s' % lx)
    t = read_bmp280(bus)
    print (t)
    t2 = read_mcu6050(bus)
    print(t2)

def one_reading():
    prepare_read(bus)
    time.sleep(1)
    read(bus)

bus = smbus.SMBus(1)



