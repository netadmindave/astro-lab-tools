"""Beat-note linewidth on the HP 8563E (the bench procedure): log scale, RBW/VBW 300 kHz, power-averaged sweeps,
-3 dB width, plus the max-hold width (slow drift). Add --sim to run without hardware."""
import sys

from astro_lab_tools import open_instrument, simulate
from astro_lab_tools.analysis.beat import measure_linewidth_sa

if "--sim" in sys.argv:                       # a laser beating on the simulated bench, so there is a beat to measure
    from astro_lab_tools.sim import World
    w = World()
    sa = simulate("hp8563e", world=w)
    import random
    w.add_rf_line(lambda: [(30e6 + random.gauss(0, 0.3e6), -25.0)])   # a beat at 30 MHz wandering ~0.3 MHz rms
else:
    sa = open_instrument("hp8563e", "GPIB0::18::INSTR")
r = measure_linewidth_sa(sa, center_hz=30e6, span_hz=20e6, n=20)
print(r["writeup"])
print(f"max-hold width {r['fwhm_maxhold_hz'] / 1e6:.2f} MHz · per laser (Lorentzian) {r['per_laser_lorentz_hz'] / 1e6:.2f} MHz")
