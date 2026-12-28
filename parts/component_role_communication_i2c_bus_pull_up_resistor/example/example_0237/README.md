<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Qwiic Stemma QT Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0237 · 7e1da6

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qwiic_stemma_qt_breakout_board_pcb_adafruit_qwiic_stemma_qt_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qwiic_stemma_qt_breakout_board_pcb_adafruit_qwiic_stemma_qt_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → Net-(R2-Pad1), 2 → SCL | Optional via SJ2 to VCC. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0043/README.md) |
| R3 | 10K | 1 → Net-(R3-Pad1), 2 → SDA | Optional via SJ2 to VCC. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0043/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
