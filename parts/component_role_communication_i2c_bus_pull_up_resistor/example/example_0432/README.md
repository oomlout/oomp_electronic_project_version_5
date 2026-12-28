<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit OLED 128x32 Mono I2 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0432 · e519ca

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/README.md) · [Board pattern](../../../board_pattern_display_breakout/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → SDA_3.3V, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0066/README.md) |
| R7 | 10K | 1 → SCL_3.3V, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0067/README.md) |
| R8 | 10K | 1 → SDA_5.0V, 2 → VIN | Direct pull-up to VIN | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0066/README.md) |
| R9 | 10K | 1 → SCL_5.0V, 2 → VIN | Direct pull-up to VIN | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0067/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
