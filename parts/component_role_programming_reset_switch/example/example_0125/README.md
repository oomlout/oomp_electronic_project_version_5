<!-- atlas-category:start -->
# Reset switch · Adafruit CH552 QT Py

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0125 · 5fe10d

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb_c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | BTN_RST | A → ~{RESET}, B → 3.3V, A' → ~{RESET}, B' → 3.3V | Switch connects reset to 3.3V | [B2](../../../functional_block_programming_reset/example/example_0042/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
