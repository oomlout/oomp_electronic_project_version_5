<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit 3.5 inch 480x320 Capacitive Touch Display

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0074 · 295755

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 10K | 1 → CTP_SCL_5V, 2 → +5V | Direct pull-up to +5V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0005/README.md) |
| R14 | 10K | 1 → +5V, 2 → CTP_SDA_5V | Direct pull-up to +5V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0006/README.md) |
| R15 | 10K | 1 → VCC, 2 → CTP_SDA_3V | Direct pull-up to VCC | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0006/README.md) |
| R16 | 10K | 1 → CTP_SCL_3V, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0005/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
