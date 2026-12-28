<!-- atlas-category:start -->
# Reset bias resistor · Adafruit CH552 QT Py

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0136 · 5fe10d

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb_c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → GND, 2 → ~{RESET} | Reset connected to GND | [B2](../../../functional_block_programming_reset/example/example_0042/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
