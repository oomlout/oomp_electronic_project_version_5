<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit 2.8 inch TFT w Capacitive Touch

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0296 · 9f757f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_with_capacitive_touch_pcb_adafruit_2_8_inch_tft_w_capacitive_touch_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_parallel_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_with_capacitive_touch_pcb_adafruit_2_8_inch_tft_w_capacitive_touch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 10K | 1 → SCL_5V, 2 → +5V | Direct pull-up to +5V | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0039/README.md) |
| R14 | 10K | 1 → +5V, 2 → SDA_5V | Direct pull-up to +5V | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0040/README.md) |
| R15 | 10K | 1 → VCC, 2 → SDA_3V | Direct pull-up to VCC | [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0040/README.md) |
| R16 | 10K | 1 → SCL_3V, 2 → VCC | Direct pull-up to VCC | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0039/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
