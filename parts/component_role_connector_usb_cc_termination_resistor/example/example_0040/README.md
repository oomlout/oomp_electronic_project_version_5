<!-- atlas-category:start -->
# USB-C CC termination resistor · ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0040 · 63cfd7

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 5.1k | 1 → /CC1, 2 → GND | USB configuration channel connected to GND | [B8](../../../functional_block_analog_rail_bias/example/example_0751/README.md) |
| R3 | 5.1k | 1 → /CC2, 2 → GND | USB configuration channel connected to GND | [B9](../../../functional_block_analog_rail_bias/example/example_0752/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
