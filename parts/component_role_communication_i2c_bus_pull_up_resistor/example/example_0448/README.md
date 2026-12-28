<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit Si5351 A

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0448 · ef6f1a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/README.md) · [Board pattern](../../../board_pattern_clock_generator_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_si5351_a_clock_generator_breakout_pcb_adafruit_si5351_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 10K | 1 → SCL_3V, 2 → VDD | Direct pull-up to VDD | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0068/README.md) |
| R6 | 10K | 1 → SDA_3V, 2 → VDD | Direct pull-up to VDD | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md) |
| R7 | 10K | 1 → SDA_5V, 2 → VIN | Direct pull-up to VIN | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md) |
| R8 | 10K | 1 → SCL_5V, 2 → VIN | Direct pull-up to VIN | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0068/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
