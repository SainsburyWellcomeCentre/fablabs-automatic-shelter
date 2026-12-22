import config as cfg
import shelter
import hardware as hw

import asyncio

from microharp import HarpDevice
from microharp.usb_cdc import UsbCdcTransport


REPL = True  # Set True to keep the USB REPL alongside Harp.

device = HarpDevice(
    transport=UsbCdcTransport(repl=REPL),
    sync_uart=hw.sync_uart,
    led_pin=hw.status_led,
    who_am_i=cfg.WHO_AM_I,
    fw_version=cfg.FW_VERSION,
    hw_version=cfg.HW_VERSION,
    harp_version=cfg.HARP_VERSION,
    device_name=cfg.DEVICE_NAME,
)

shelter.attach(device)

asyncio.run(device.run())



