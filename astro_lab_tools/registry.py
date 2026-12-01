"""Every instrument the bench uses: what it is, how it connects, and how to open or simulate it.

    >>> from astro_lab_tools import list_instruments, info
    >>> list_instruments()
    ['aq6370c', 'ffc100', 'hp8168', ...]
    >>> info("hp8563e").connection.protocol
    'HP 8560-series command language (CF, SP, RB, VB, TS, MKPK, TRA?)'
"""
from __future__ import annotations

import importlib
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional


@dataclass(frozen=True)
class Connection:
    bus: str                         # "GPIB", "USB-TMC", "serial", "Bluetooth LE", "Ethernet (TCP)"
    protocol: str                    # command language / framing
    address: str                     # example address
    settings: str = ""               # baud, terminator, port …
    via: str = ""                    # what the PC needs (VISA driver, USB serial driver, bleak …)


@dataclass(frozen=True)
class Instrument:
    kind: str
    maker: str
    model: str
    category: str
    cls: str                         # "module:Class" under astro_lab_tools.instruments
    connection: Connection
    sim_address: str = ""            # address the simulator uses
    notes: str = ""
    used_by: tuple = ()

    def driver_class(self):
        mod, name = self.cls.split(":")
        return getattr(importlib.import_module("astro_lab_tools.instruments." + mod), name)


VISA = "a VISA library (Keysight IO Libraries or NI-VISA) + pyvisa"

INSTRUMENTS: Dict[str, Instrument] = {i.kind: i for i in (
    Instrument("hp8563e", "HP / Agilent", "8563E spectrum analyzer (9 kHz – 26.5 GHz)", "RF", "hp8563e:HP8563E",
               Connection("GPIB", "HP 8560-series command language (CF, SP, RB, VB, TS, MKPK, TRA?)",
                          "GPIB0::18::INSTR", "", VISA),
               "GPIB0::18::INSTR", "Not SCPI. Trace in the current amplitude unit (LIN: volts/watts). 10 MHz FREF EXT/INT.",
               ("Lab Tools", "Laser Lock")),
    Instrument("aq6370c", "Yokogawa", "AQ6370C optical spectrum analyzer", "optical", "aq6370c:AQ6370C",
               Connection("GPIB / LAN", "SCPI (AQ6370 remote commands)", "GPIB1::1::INSTR", "", VISA),
               "GPIB1::1::INSTR", "Wavelengths in nm; AUTO measurement completes on :STAT:OPER:EVEN? bit 4.",
               ("Lab Tools",)),
    Instrument("pm100usb", "Thorlabs", "PM100USB power meter", "optical", "pm100usb:PM100USB",
               Connection("USB-TMC", "SCPI", "USB0::0x1313::0x8072::P2000123::INSTR", "", VISA),
               "USB0::0x1313::0x8072::P2000123::INSTR", "Wavelength correction limited to the head's range.",
               ("Lab Tools",)),
    Instrument("rigol_mho5104", "Rigol", "MHO5104 oscilloscope", "RF", "rigol_mho5104:RigolMHO5104",
               Connection("USB-TMC / LAN", "SCPI (MHO/DHO5000 programming guide)",
                          "USB0::0x1AB1::0x0450::MHO5C283M0017::INSTR", "or TCPIP::192.168.1.10::INSTR", VISA),
               "USB0::0x1AB1::0x0450::MHO5C283M0017::INSTR",
               "889 settings parsed from the programming guide: see scpi_reference('rigol_mho5104').",
               ("Lab Tools",)),
    Instrument("hp8168", "HP / Agilent", "8168D/E tunable laser source", "laser", "hp8168:HP8168",
               Connection("GPIB", "SCPI-like (:WAVE, :POW, :OUTP, *SAV / *RCL)", "GPIB2::2::INSTR", "", VISA),
               "GPIB2::2::INSTR", "8168D: 100 pm grid; coherence control front-panel only.", ("Lab Tools", "Laser Lock")),
    Instrument("sws17101", "JDSU", "SWS17101 tunable laser (TUNICS-based)", "laser", "sws17101:SWS17101",
               Connection("GPIB", "TUNICS commands (L=, P=, F?, LIMIT?, DBM, ENABLE / DISABLE), status-byte gated",
                          "GPIB2::10::INSTR", "", VISA),
               "GPIB2::10::INSTR", "Answers *IDN? L? P? F? LIMIT? SPEED? only; no unit query (power kept in dBm).",
               ("Lab Tools", "Laser Lock")),
    Instrument("jds6600", "Koolertron", "JDS6600 DDS function generator", "RF", "jds6600:JDS6600",
               Connection("serial", "JDS6600 ':w..=' / ':r..=' protocol", "COM7", "115200 baud, CH340 USB serial",
                          "pyserial + CH340 driver"), "COM7", "", ("Lab Tools",)),
    Instrument("wbsg2", "WB", "WB-SG2-20G signal generator", "RF", "wbsg2:WBSG2",
               Connection("serial", "WB-SG2 ASCII ($..* framed)", "COM9", "9600 baud, FTDI USB serial, '*' terminator",
                          "pyserial + FTDI driver"), "COM9", "Contrast 0–63, power 0–31.", ("Lab Tools",)),
    Instrument("superk", "NKT Photonics", "SuperK COMPACT supercontinuum laser", "laser", "superk:SuperKCompact",
               Connection("serial", "NKT Interbus telegrams (SOT / CRC-16 / EOT)", "COM12",
                          "115200 baud, CP210x USB serial", "pyserial + CP210x driver"), "COM12", "", ("Lab Tools",)),
    Instrument("splicer", "Signal Fire", "AI-9 fusion splicer", "optical", "splicer:Splicer",
               Connection("Bluetooth LE", "GATT FFE0 / FFE1 serial bridge; frames 7E 7E cmd len … CRC AA",
                          "EC:B2:A4:00:A2:D2", "", "bleak (pip install astro-lab-tools[ble])"),
               "SIM", "Read-only commands only (no lock / firmware commands); records 71 bytes.", ("Lab Tools",)),
    Instrument("sliceopl", "Vescent", "SLICE-OPL offset phase-lock servo", "lock", "sliceopl:SliceOPL",
               Connection("serial", "SLICE-OPL ASCII commands (SERVO, BNTGT, PLLMIN / PLLMAX, PLLINVT, READBN? …)",
                          "COM4", "115200 baud, CR line end", "pyserial"), "COM4",
               "refresh_target(): target +8 Hz and back (drift recalibration).", ("Vescent Comb", "Laser Lock")),
    Instrument("ffc100", "Vescent", "FFC-100 frequency comb", "lock", "ffc100:FFC100",
               Connection("serial", "FFC-100 ASCII commands (MSTRCTL, MODELOK?, CATSETP, SLSRVEN, PZTMOMD …)",
                          "COM3", "115200 baud, CR LF line end", "pyserial"), "COM3",
               "Laser states OFF / STANDBY / LASER ON, stepped (never OFF → ON).", ("Vescent Comb",)),
    Instrument("slicefpga", "Vescent", "SLICE-FPGA-II (f_ceo / optical lock)", "lock", "slicefpga:SliceFPGA",
               Connection("Ethernet (TCP)", "SLICE-FPGA register protocol (vendor package, instruments/fpga)",
                          "192.168.0.150", "TCP port 5000", "network"), "127.0.0.1",
               "Blank after power-up: push a config (push_config_file). Vendor code: see NOTICE.md.",
               ("Vescent Comb",)),
)}


def list_instruments(category: Optional[str] = None) -> List[str]:
    return sorted(k for k, i in INSTRUMENTS.items() if category is None or i.category == category)


def info(kind: str) -> Instrument:
    try:
        return INSTRUMENTS[kind]
    except KeyError:
        raise KeyError(f"unknown instrument {kind!r}; known: {', '.join(list_instruments())}") from None


def open_instrument(kind: str, address: Optional[str] = None, **kw) -> Any:
    """Open a real instrument: VISA ones by resource string, serial ones by COM port, the splicer by Bluetooth
    address, the SLICE-FPGA-II by IP address (``port=`` for TCP)."""
    i = info(kind)
    cls = i.driver_class()
    address = address or i.connection.address
    if kind == "slicefpga":
        return cls(host=address, **kw)
    return cls(address, **kw)


# ---- simulators ------------------------------------------------------------------------------------------------
_SIM_INSTALL = {
    "hp8563e": "hp8563e", "aq6370c": "aq6370c", "pm100usb": "pm100usb", "rigol_mho5104": "rigol_mho5104",
    "hp8168": "lasers", "sws17101": "lasers", "jds6600": "jds6600", "wbsg2": "wbsg2", "superk": "superk",
    "sliceopl": "comb", "ffc100": "comb", "slicefpga": "comb",
}


def simulate(kind: str, world=None) -> Any:
    """The driver connected to a simulated instrument — same methods and options as the real one, no hardware.
    Pass ``world`` to put several simulated instruments on one bench (e.g. a laser and the analyzer seeing it)."""
    from .sim.world import World
    i = info(kind)
    w = world or World()
    if kind == "splicer":
        from .sim.models.splicer import SimTransport, SplicerModel
        return i.driver_class()("SIM", transport=SimTransport(SplicerModel()))
    mod = importlib.import_module("astro_lab_tools.sim.models." + _SIM_INSTALL[kind])
    if not getattr(w, f"_installed_{_SIM_INSTALL[kind]}", False):
        mod.install(w)
        setattr(w, f"_installed_{_SIM_INSTALL[kind]}", True)
    cls = i.driver_class()
    if kind == "slicefpga":
        return cls(host="127.0.0.1", port=w.fpga_sim.port)
    if i.connection.bus == "serial":
        port = i.sim_address
        baud = {"wbsg2": 9600}.get(kind, 115200)
        return cls(port, ser=w.serial_factory(port, baud, 1.0))
    inst = w.resource_manager().open_resource(i.sim_address)
    return cls(i.sim_address, inst=inst)


# ---- commands and options --------------------------------------------------------------------------------------
@dataclass
class Command:
    name: str
    signature: str
    doc: str


def commands(kind: str):
    """Every setting the driver exposes (key, label, group, type, unit, choices, tip): the Opt list."""
    cls = info(kind).driver_class()
    return list(getattr(cls, "OPTIONS", ()) or ())


def methods(kind: str) -> List[Command]:
    """Every public driver method (name, signature, first line of its docstring) — the driver's commands."""
    import inspect
    cls = info(kind).driver_class()
    out = []
    for name, m in inspect.getmembers(cls, predicate=inspect.isfunction):
        if name.startswith("_"):
            continue
        try:
            sig = str(inspect.signature(m)).replace("(self, ", "(").replace("(self)", "()")
        except (TypeError, ValueError):
            sig = "(…)"
        doc = (inspect.getdoc(m) or "").split("\n")[0]
        out.append(Command(name, sig, doc))
    return out


def scpi_reference(kind: str = "rigol_mho5104") -> List[Dict[str, Any]]:
    """Command catalogues parsed from programming guides (today: the Rigol MHO/DHO5000 guide, 889 settings)."""
    if kind != "rigol_mho5104":
        return []
    import json
    import os
    p = os.path.join(os.path.dirname(__file__), "instruments", "rigol_mho5104_guide_options.json")
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)
