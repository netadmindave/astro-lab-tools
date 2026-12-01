"""Download the newest splice records from the Signal Fire splicer over Bluetooth (read only). --sim: simulated."""
import sys

from astro_lab_tools import open_instrument, simulate

sp = simulate("splicer") if "--sim" in sys.argv else open_instrument("splicer", "EC:B2:A4:00:A2:D2")
print(sp.identify())
r = sp.records_last(10)
for rec in r["records"]:
    print(rec["number"], rec["datetime"], rec["result"], rec.get("loss_db"))
