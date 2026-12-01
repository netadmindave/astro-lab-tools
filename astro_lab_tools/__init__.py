"""astro-lab-tools — drivers, command sets and connection protocols for the bench instruments.

    from astro_lab_tools import list_instruments, info, open_instrument, simulate, commands, methods

    sa = open_instrument("hp8563e", "GPIB0::18::INSTR")      # real instrument
    sa = simulate("hp8563e")                                 # same driver, simulated (no hardware)
    sa.identify()                                            # model / serial
    for o in commands("hp8563e"):                            # every setting: key, label, unit, choices …
        print(o.key, o.label, o.unit)
    sa.read_option("center_hz"); sa.write_option("span_hz", 20e6)

Driver classes can also be imported directly, e.g. ``from astro_lab_tools.instruments.hp8563e import HP8563E``.
"""
from __future__ import annotations

__version__ = "0.1.0"

from .registry import (INSTRUMENTS, Command, Connection, Instrument, commands, info, list_instruments,  # noqa: F401
                       methods, open_instrument, scpi_reference, simulate)
from .core.base import Device, DeviceError, Identity, Opt, SafetyError  # noqa: F401

_CLASSES = {"HP8563E": "hp8563e", "AQ6370C": "aq6370c", "PM100USB": "pm100usb", "RigolMHO5104": "rigol_mho5104",
            "HP8168": "hp8168", "SWS17101": "sws17101", "JDS6600": "jds6600", "WBSG2": "wbsg2",
            "SuperKCompact": "superk", "Splicer": "splicer", "SliceOPL": "sliceopl", "FFC100": "ffc100",
            "SliceFPGA": "slicefpga"}


def __getattr__(name):                     # from astro_lab_tools import HP8563E (imported only when used)
    if name in _CLASSES:
        return info(_CLASSES[name]).driver_class()
    raise AttributeError(name)


__all__ = ["INSTRUMENTS", "list_instruments", "info", "open_instrument", "simulate", "commands", "methods",
           "scpi_reference", "Device", "Identity", "Opt", "SafetyError", "DeviceError", *_CLASSES]
