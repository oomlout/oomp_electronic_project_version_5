<!-- pattern-examples:start -->
# pico dev · example_0032

[board_pattern_unclassified_pcb_only](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_u2if_pico_dev_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e556e4)

[<img src="../../../oomp_project_github_adafruit_u2if_pico_dev_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e556e4 modules">](../../../oomp_project_github_adafruit_u2if_pico_dev_current/README.md#inside-the-board)

Source · adafruit · e556e4 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_u2if_pico_dev_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · CP | [B1](../../../functional_block_power_supply_bypass/example/example_0743/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × CP | [B2](../../../functional_block_power_supply_bypass/example/example_0744/README.md), [B3](../../../functional_block_power_supply_bypass/example/example_0745/README.md), [B4](../../../functional_block_power_supply_bypass/example/example_0746/README.md), [B5](../../../functional_block_power_supply_bypass/example/example_0747/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · SS14 | [B6](../../../functional_block_analog_diode/example/example_0278/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D2 · LED | [B7](../../../functional_block_indicator_status/example/example_0346/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 4 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1151/README.md), [B20](../../../functional_block_connector_header/example/example_1162/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | 2 × 6 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1172/README.md), [B28](../../../functional_block_connector_header/example/example_1170/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 5 pads · 2.54 mm + 1 more | [B10](../../../functional_block_connector_header/example/example_1152/README.md), [B16](../../../functional_block_connector_header/example/example_1158/README.md), [B19](../../../functional_block_connector_header/example/example_1161/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 3 × 3 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_1153/README.md), [B12](../../../functional_block_connector_header/example/example_1154/README.md), [B15](../../../functional_block_connector_header/example/example_1157/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | 2 × 3 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1155/README.md), [B14](../../../functional_block_connector_header/example/example_1156/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 5 pads · 2.54 mm · 4 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1159/README.md), [B23](../../../functional_block_connector_header/example/example_1165/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | J2 · 4 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1160/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 5 × 4 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1163/README.md), [B22](../../../functional_block_connector_header/example/example_1164/README.md), [B24](../../../functional_block_connector_header/example/example_1166/README.md), [B25](../../../functional_block_connector_header/example/example_1167/README.md), [B26](../../../functional_block_connector_header/example/example_1168/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J8 · 3 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1169/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1171/README.md) |
| [MOSFET](../../../../navigation/functional_block/level_translation/mosfet/README.md) | Q1 · BSS138 | [B30](../../../functional_block_level_translation_mosfet/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10k | [B31](../../../functional_block_analog_rail_bias/example/example_0642/README.md), [B32](../../../functional_block_analog_rail_bias/example/example_0643/README.md), [B33](../../../functional_block_analog_rail_bias/example/example_0644/README.md), [B34](../../../functional_block_analog_rail_bias/example/example_0645/README.md), [B35](../../../functional_block_analog_rail_bias/example/example_0646/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · RESET | [B36](../../../functional_block_programming_reset/example/example_0086/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW_GP9 · SW_GP8 | [B37](../../../functional_block_input_switch/example/example_0383/README.md), [B38](../../../functional_block_input_switch/example/example_0384/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | U1 · Pico | [B39](../../../functional_block_unresolved_device/example/example_0018/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | U2 · SSD1306_I2C | [B40](../../../functional_block_display_panel/example/example_0045/README.md) |
<!-- pattern-examples:end -->
