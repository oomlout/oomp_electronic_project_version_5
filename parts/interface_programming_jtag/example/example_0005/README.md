<!-- atlas-category:start -->
# JTAG · Micro Mod Teensy Lockable

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0005 · 521f34

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_teensy/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | IMXRT1062DV10X10 | E14 → JTAG_TMS, F12 → JTAG_TCK, F14 → JTAG_TDI, G13 → JTAG_TDO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_imxrt1062/example/example_0002/README.md) |
| U3 | MKL02Z32VFG4 | 5 → JTAG_TMS, 6 → JTAG_TDO, 7 → JTAG_TDI, 8 → JTAG_TCK | Signal names on the same device | [B30](../../../functional_block_programming_debug_controller/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Micro Mod Teensy Lockable](summary.svg)](summary.svg)
<!-- atlas-category:end -->
