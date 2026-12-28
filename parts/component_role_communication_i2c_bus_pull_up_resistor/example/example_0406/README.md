<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit MPR121 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0406 · d87c7e

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpr121_pcb_adafruit_mpr121_breakout_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpr121_pcb_adafruit_mpr121_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0057/README.md) |
| R2 | 10K | 1 → SDA_5V, 2 → VIN | Direct pull-up to VIN | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0057/README.md) |
| R3 | 10K | 1 → SCL_3V, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0058/README.md) |
| R4 | 10K | 1 → SCL_5V, 2 → VIN | Direct pull-up to VIN | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0058/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
