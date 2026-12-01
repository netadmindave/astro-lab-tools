# astro-lab-tools

Drivers, command sets and connection protocols for the CREOL frequency-comb bench instruments — importable from any
Python script, no GUI. The same drivers run the **Vescent Comb-GPS Locking**, **Tunable Laser Stabilization** and
**Lab Tools Management** apps.

```python
from astro_lab_tools import list_instruments, info, open_instrument, simulate, commands, methods

sa = open_instrument("hp8563e", "GPIB0::18::INSTR")     # a real instrument
sa = simulate("hp8563e")                                 # the same driver on a simulated instrument
print(sa.identify())                                     # model, serial, firmware
sa.write_option("span_hz", 20e6)                         # every setting by key …
print(sa.read_option("center_hz"))
for o in commands("hp8563e"):                            # … listed with label, unit, range and command strings
    print(o.key, o.label, o.unit, o.get, o.set)
for m in methods("hp8563e"):                             # every driver command (method)
    print(m.name, m.signature, m.doc)
```

## Instruments

| Kind | Instrument | Bus | Protocol |
|---|---|---|---|
| `hp8563e` | HP 8563E spectrum analyzer | GPIB | HP 8560-series language |
| `aq6370c` | Yokogawa AQ6370C OSA | GPIB / LAN | SCPI |
| `pm100usb` | Thorlabs PM100USB power meter | USB-TMC | SCPI |
| `rigol_mho5104` | Rigol MHO5104 oscilloscope | USB-TMC / LAN | SCPI (889-setting guide) |
| `hp8168` | HP 8168D/E tunable laser | GPIB | SCPI-like |
| `sws17101` | JDSU SWS17101 tunable laser | GPIB | TUNICS commands |
| `jds6600` | Koolertron JDS6600 generator | serial 115200 | JDS6600 protocol |
| `wbsg2` | WB-SG2-20G signal generator | serial 9600 | WB-SG2 ASCII |
| `superk` | NKT SuperK COMPACT | serial 115200 | NKT Interbus |
| `splicer` | Signal Fire AI-9 fusion splicer | Bluetooth LE | FFE0/FFE1 frames |
| `sliceopl` | Vescent SLICE-OPL | serial 115200 | SLICE-OPL ASCII |
| `ffc100` | Vescent FFC-100 comb | serial 115200 | FFC-100 ASCII |
| `slicefpga` | Vescent SLICE-FPGA-II | Ethernet (TCP 5000) | SLICE register protocol |

Full reference — connection details, every setting with its command strings, every method:
[docs/instruments.md](docs/instruments.md). Rigol programming-guide settings:
[docs/rigol-mho5104-guide.md](docs/rigol-mho5104-guide.md).

## Install

```bat
python -m pip install git+https://github.com/netadmindave/astro-lab-tools.git
python -m pip install "astro-lab-tools[ble] @ git+https://github.com/netadmindave/astro-lab-tools.git"   (splicer)
```

GPIB / USB-TMC instruments need a VISA library on the PC (Keysight IO Libraries or NI-VISA); serial instruments
their USB-serial driver (CH340, FTDI, CP210x); the splicer needs `bleak` (the `[ble]` extra).

## Without hardware

`simulate(kind)` returns the real driver connected to a simulated instrument, so scripts can be written and tested
anywhere. Instruments that interact share a bench:

```python
from astro_lab_tools import simulate
from astro_lab_tools.sim import World
w = World()
laser, sa = simulate("hp8168", world=w), simulate("hp8563e", world=w)   # the analyzer sees the laser's beat
```

## Examples

See [examples/](examples/): spectrum-analyzer linewidth, laser + power meter sweep, comb status, splicer records.

## Safety

The drivers refuse unsafe operations unless asked explicitly (`SafetyError`): e.g. the SLICE-FPGA-II config push
needs `confirm=True` (it ramps the 100 V boost converter), the FFC-100 laser steps OFF → STANDBY → LASER ON, and the
splicer driver sends read-only commands only.

## Licence

BSD-3-Clause — see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) (trademarks, Vescent SLICE-FPGA code).
