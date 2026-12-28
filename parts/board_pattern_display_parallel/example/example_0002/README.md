<!-- pattern-examples:start -->
# Adafruit 3.5 inch 480x320 Capacitive Touch Display · example_0002

[board_pattern_display_parallel](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=295755)

[<img src="../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/presentation/module_square.svg" width="540" alt="295755 modules">](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md#inside-the-board)

Source · adafruit · 295755 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Backlight](../../../../navigation/functional_block/display/backlight/README.md) | U3 · tps61169 | [B1](../../../functional_block_display_backlight/example/example_0002/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0005/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0006/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | X2 · DISP_LCD_3.5IN_320X480CTP_50PIN | [B4](../../../functional_block_display_panel/example/example_0009/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U4 · AP2112K-3.3<br>Input bypass C5 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0011/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 8 × 10K | [B6](../../../functional_block_analog_rail_bias/example/example_0122/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0127/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0128/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0129/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0123/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0124/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0125/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0126/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ3 · SOLDERJUMPER | [B14](../../../functional_block_configuration_strap/example/example_0058/README.md) |
| [Flex](../../../../navigation/functional_block/connector/flex/README.md) | X1 · EYE_SPI_DISPLAY_FLIP | [B15](../../../functional_block_connector_flex/example/example_0002/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 20 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0211/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 20 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_0212/README.md) |
| [74lvc245](../../../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) | 2 × 74LVC245 | [B18](../../../functional_block_level_translation_integrated_74lvc245/example/example_0003/README.md), [B19](../../../functional_block_level_translation_integrated_74lvc245/example/example_0004/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X3 · MICROSD | [B20](../../../functional_block_memory_removable/example/example_0009/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 10uF | [B21](../../../functional_block_power_supply_bypass/example/example_0233/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0234/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0235/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0236/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 10uF | [B25](../../../functional_block_power_supply_bypass/example/example_0237/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0238/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | IC4 · APX803-SAG | [B27](../../../functional_block_programming_reset/example/example_0014/README.md) |
<!-- pattern-examples:end -->
