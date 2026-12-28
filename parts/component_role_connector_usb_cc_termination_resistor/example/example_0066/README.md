<!-- atlas-category:start -->
# USB-C CC termination resistor · ESP32S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0066 · b2b6b3

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 5.1k | 1 → /CC1_1, 2 → GND | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0178/README.md) |
| R3 | 5.1k | 1 → /CC2_1, 2 → GND | USB configuration channel connected to GND | [B1](../../../functional_block_connector_usb/example/example_0178/README.md) |
| R7 | 5.1k | 1 → /CC1_2, 2 → GND | USB configuration channel connected to GND | [B2](../../../functional_block_connector_usb/example/example_0179/README.md) |
| R8 | 5.1k | 1 → /CC2_2, 2 → GND | USB configuration channel connected to GND | [B2](../../../functional_block_connector_usb/example/example_0179/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
