"""FFC-100, SLICE-OPL #1 and SLICE-FPGA-II at a glance (read only). --sim: a simulated comb bench."""
import sys

from astro_lab_tools import open_instrument, simulate
from astro_lab_tools.sim import World

if "--sim" in sys.argv:
    w = World()
    ffc, opl, fpga = (simulate(k, world=w) for k in ("ffc100", "sliceopl", "slicefpga"))
else:
    ffc, opl = open_instrument("ffc100", "COM3"), open_instrument("sliceopl", "COM4")
    fpga = open_instrument("slicefpga", "192.168.0.150")
fpga.attach()
print("FFC-100   laser", ffc.STATE.get(ffc.get_state()), "· mode-locked", ffc.mode_locked(),
      f"· cavity {ffc.cav_temp():.4f} °C")
print("OPL #1    servo", opl.servo_on(), f"· beat {opl.read_beatnote()} MHz · target {opl.get_target_beatnote()} MHz")
print("FPGA      f_ceo locked", fpga.is_locked("ceo"), "· blank" if fpga.unconfigured("ceo") else "")
