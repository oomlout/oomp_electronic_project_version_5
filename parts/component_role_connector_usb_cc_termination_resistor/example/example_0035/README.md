<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit QT Py ESP32 Pico

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0035 · 4edbf9

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_pico_pcb_adafruit_qt_py_esp32_pico_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 5.1K | 1 → GND, 2 → CC2 | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0058/README.md) |
| R6 | 5.1K | 1 → GND, 2 → CC1 | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0058/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
