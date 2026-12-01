"""Step the HP 8168 laser across a range and read the PM100USB at each wavelength (wavelength correction set to
match). --sim: a simulated bench where the meter sees the laser."""
import sys
import time

from astro_lab_tools import open_instrument, simulate
from astro_lab_tools.sim import World

if "--sim" in sys.argv:
    w = World()
    laser, pm = simulate("hp8168", world=w), simulate("pm100usb", world=w)
else:
    laser = open_instrument("hp8168", "GPIB2::2::INSTR")
    pm = open_instrument("pm100usb", "USB0::0x1313::0x8072::P2000123::INSTR")
laser.output_on(confirm=True)
try:
    for wl in (1549.9, 1550.0, 1550.1, 1550.2):
        laser.set_wavelength_nm(wl)
        pm.set_wavelength_nm(wl)
        time.sleep(0.2)
        print(f"{wl:.3f} nm   {pm.read_power_w() * 1e3:.4f} mW")
finally:
    laser.output_off()
