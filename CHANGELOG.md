# Changelog

## 0.1.0
* First release: drivers for 13 instruments from the Lab Tools Management, Tunable Laser Stabilization and Vescent
  Comb-GPS Locking apps (newest version of each; SLICE-OPL merged from both apps; HP 8168 with *SAV / *RCL).
* Registry: `list_instruments`, `info` (maker, model, bus, protocol, address, PC requirements), `open_instrument`,
  `simulate`, `commands` (settings with command strings), `methods`, `scpi_reference` (Rigol guide, 889 settings).
* Simulators for every instrument (`astro_lab_tools.sim.World` for instruments that interact).
* `astro_lab_tools.analysis.beat`: beat FWHM, LIN-screen unit conversion, HP 8563E linewidth procedure.
* Generated reference: `docs/instruments.md`, `docs/rigol-mho5104-guide.md` (`tools/gen_reference.py`).
