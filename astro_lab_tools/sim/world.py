"""The simulated bench: holds each instrument's model and the couplings between them (beat, RF lines, PZT).

Built from the bench apps' simulator, without their device-discovery hooks. ``astro_lab_tools.simulate()`` uses it.
"""
from __future__ import annotations

from typing import Callable, Dict, List, Optional, Tuple

from ..core.serialio import PortInfo
from .base import SilentModel
from .fakeio import FakeResourceManager, FakeSerial  # noqa: F401


class World:
    def __init__(self, speed: float = 1.0, cavity_tau_s: float = 3.0):
        self.speed = speed
        self.cavity_tau_s = cavity_tau_s
        self._ports: List[PortInfo] = []
        self._serial: Dict[str, Tuple] = {}
        self.visa_models: Dict[str, object] = {"GPIB0::1::INSTR": SilentModel()}
        self._rf: List[Callable[[], List[Tuple[float, float]]]] = []
        self._cleanup: List[Callable[[], None]] = []
        self.models: Dict[str, object] = {}
        # two Bluetooth ports, so the "skip Bluetooth" path is always exercised
        for n in (5, 6):
            self._ports.append(PortInfo(f"COM{n}", f"Standard Serial over Bluetooth link (COM{n})",
                                        "BTHENUM\\{00%d}" % n, None, None, ""))

    # ---- what add-ons call ---------------------------------------------------------------------
    def add_serial(self, info: PortInfo, handler, terminator: bytes = b"\r", expected_baud: int = 115200,
                   strip_lf: bool = True) -> None:
        self._ports.append(info)
        self._serial[info.device] = (handler, terminator, expected_baud, strip_lf)

    def add_visa(self, resource: str, model, listed: bool = True) -> None:
        """listed=False: reachable but not in VISA's own list (like a LAN instrument)."""
        self.visa_models[resource] = model
        if not listed:
            if not hasattr(self, "unlisted_visa"):
                self.unlisted_visa = set()
            self.unlisted_visa.add(resource)

    def add_rf_line(self, fn: Callable[[], List[Tuple[float, float]]]) -> None:
        self._rf.append(fn)

    def on_uninstall(self, fn: Callable[[], None]) -> None:
        self._cleanup.append(fn)

    # ---- couplings (overridden by add-on sims; safe defaults) ---------------------------------------
    def rf_lines(self) -> List[Tuple[float, float]]:
        out: List[Tuple[float, float]] = []
        for fn in self._rf:
            try:
                out += list(fn())
            except Exception:
                pass
        return out

    def beat_offset_hz(self, opl) -> float:
        return 1.8e6

    def beat_phase_rms(self) -> float:
        return 0.05

    def pzt_out(self) -> float:
        return 0.0

    # ---- plumbing ------------------------------------------------------------------------------------
    def ports(self) -> List[PortInfo]:
        return list(self._ports)

    def serial_factory(self, port: str, baudrate: int = 115200, timeout: float = 1.0):
        if port not in self._serial:
            raise OSError(f"could not open port {port}")
        handler, term, baud, strip = self._serial[port]
        return FakeSerial(port, handler, term, baudrate, timeout, expected_baud=baud, strip_lf=strip)

    def resource_manager(self) -> FakeResourceManager:
        """A pyvisa-like resource manager over this world's VISA models."""
        rm = FakeResourceManager(self.visa_models)
        rm.unlisted = getattr(self, "unlisted_visa", set())
        return rm

    def close(self) -> None:
        for fn in list(self._cleanup):
            try:
                fn()
            except Exception:
                pass
        self._cleanup.clear()
