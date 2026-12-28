<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Neo Trellis 4x4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0123 · 41bc90

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/README.md) · [Board pattern](../../../board_pattern_input_keypad/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_4x4_pcb_adafruit_neo_trellis_4x4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → SDA_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B18](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0013/README.md) |
| R5 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B17](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0043/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
