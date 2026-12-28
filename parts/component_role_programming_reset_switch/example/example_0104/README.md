<!-- atlas-category:start -->
# Reset switch · Adafruit QT Py ESP32 Pico

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0104 · 4edbf9

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q2 | reset | A → ~{RESET}, B → GND, A' → ~{RESET}, B' → GND | Switch connects reset to GND | [B4](../../../functional_block_programming_boot/example/example_0007/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
