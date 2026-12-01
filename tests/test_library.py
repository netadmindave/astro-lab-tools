"""Every instrument opens in simulation, identifies itself and exposes its commands; the registry is complete."""
import pytest

import astro_lab_tools as A
from astro_lab_tools.sim import World

KINDS = A.list_instruments()


def test_registry_complete():
    assert set(KINDS) == {"aq6370c", "ffc100", "hp8168", "hp8563e", "jds6600", "pm100usb", "rigol_mho5104",
                          "slicefpga", "sliceopl", "splicer", "superk", "sws17101", "wbsg2"}
    for k in KINDS:
        i = A.info(k)
        assert i.connection.bus and i.connection.protocol and i.connection.address and i.maker
        assert i.driver_class().KIND == k                   # registry and driver agree


@pytest.mark.parametrize("kind", [k for k in KINDS if k not in ("ffc100", "sliceopl", "slicefpga")])
def test_simulated_instrument_identifies(kind):
    d = A.simulate(kind)
    ident = d.identify()
    assert ident.model
    assert A.methods(kind)                                   # its commands are listed
    for o in A.commands(kind)[:5]:                           # settings readable by key
        if o.get is not None:
            d.read_option(o.key)
    try:
        d.close()
    except Exception:
        pass


def test_comb_instruments_on_one_bench():
    w = World()
    try:
        ffc, opl, fpga = (A.simulate(k, world=w) for k in ("ffc100", "sliceopl", "slicefpga"))
        assert ffc.identify().model == "FFC-100" and opl.identify().model == "SLICE-OPL"
        assert fpga.identify().model.startswith("SLICE-FPGA")
        assert hasattr(opl, "refresh_target") and hasattr(opl, "set_pll_invert")   # merged from both apps
        assert ffc.STATE == {0: "OFF", 1: "STANDBY", 2: "LASER ON"}
    finally:
        w.close()


def test_write_option_round_trip():
    sa = A.simulate("hp8563e")
    sa.write_option("span_hz", 20e6)
    assert abs(sa.read_option("span_hz") - 20e6) < 1


def test_rigol_programming_guide_reference():
    ref = A.scpi_reference("rigol_mho5104")
    assert len(ref) == 889 and all("command" in r or "cmd" in r or "key" in r for r in ref[:20])


def test_beat_linewidth_on_a_simulated_bench():
    from astro_lab_tools.analysis.beat import measure_linewidth_sa, to_dbm
    assert abs(to_dbm([0.2236], "V")[0]) < 0.01                 # 223.6 mV = 0 dBm (50 ohm)
    w = World()
    laser = A.simulate("hp8168", world=w)
    sa = A.simulate("hp8563e", world=w)
    laser.output_on()
    r = measure_linewidth_sa(sa, 50e6, span_hz=20e6, n=3, find_span_hz=None)
    assert r["sweeps"] == 3 and "−3 dB" in r["conditions"]


def test_import_driver_classes_by_name():
    from astro_lab_tools import HP8563E, SliceOPL, Splicer
    assert HP8563E.KIND == "hp8563e" and SliceOPL.KIND == "sliceopl" and Splicer.KIND == "splicer"
