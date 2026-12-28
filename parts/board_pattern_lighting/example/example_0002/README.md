<!-- pattern-examples:start -->
# EL Sequencer · example_0002

[board_pattern_lighting](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6)

[<img src="../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5cf2a6 modules">](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md#inside-the-board)

Source · sparkfun · 5cf2a6 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lm317/README.md) | U1 · LM317 | [B1](../../../functional_block_power_supply_linear_regulator_lm317/example/example_0001/README.md) |
| [Triac](../../../../navigation/functional_block/drive/triac/README.md) | 8 × Z0103MN | [B2](../../../functional_block_drive_triac/example/example_0001/README.md), [B3](../../../functional_block_drive_triac/example/example_0002/README.md), [B4](../../../functional_block_drive_triac/example/example_0003/README.md), [B5](../../../functional_block_drive_triac/example/example_0004/README.md), [B6](../../../functional_block_drive_triac/example/example_0005/README.md), [B7](../../../functional_block_drive_triac/example/example_0006/README.md), [B8](../../../functional_block_drive_triac/example/example_0007/README.md), [B9](../../../functional_block_drive_triac/example/example_0008/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · Power | [B10](../../../functional_block_indicator_status_power/example/example_0229/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | LED2 · Status | [B11](../../../functional_block_indicator_activity/example/example_0571/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328p/README.md) | U3 · ATMEGA328P<br>Local bypass C4 · Local bypass C6 | [B12](../../../functional_block_controller_microcontroller_atmega328p/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) | U2 · MIC5219-3.3<br>Output bypass C3 | [B13](../../../functional_block_power_supply_linear_regulator_mic521933/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 10uF | [B14](../../../functional_block_analog_capacitor/example/example_1099/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1239/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1100/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 2K · 10K | [B17](../../../functional_block_analog_rail_bias/example/example_1305/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1306/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1467/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K | [B20](../../../functional_block_analog_resistor/example/example_0762/README.md), [B21](../../../functional_block_analog_resistor/example/example_0763/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y1 · 8MHz | [B22](../../../functional_block_clock_resonator/example/example_0026/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ2 · SOLDERJUMPERNO | [B23](../../../functional_block_configuration_strap/example/example_0681/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J1 · 2 pads · 2 mm | [B24](../../../functional_block_connector_battery/example/example_0053/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP3 · 6 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_1951/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | 8 × 2 pads · 2.54 mm · 8 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1952/README.md), [B28](../../../functional_block_connector_header/example/example_2727/README.md), [B29](../../../functional_block_connector_header/example/example_1954/README.md), [B30](../../../functional_block_connector_header/example/example_2728/README.md), [B31](../../../functional_block_connector_header/example/example_1955/README.md), [B32](../../../functional_block_connector_header/example/example_1956/README.md), [B33](../../../functional_block_connector_header/example/example_1957/README.md), [B34](../../../functional_block_connector_header/example/example_1958/README.md), [B37](../../../functional_block_connector_header/example/example_1959/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1953/README.md), [B35](../../../functional_block_connector_header/example/example_2722/README.md), [B36](../../../functional_block_connector_header/example/example_2723/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP4 · 8 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_1960/README.md) |
| [Data only · JST](../../../../navigation/functional_block/connector/data/jst/2_mm/README.md) | 10 × 2 pads · 2 mm | [B39](../../../functional_block_connector_jst/example/example_0092/README.md), [B40](../../../functional_block_connector_jst/example/example_0093/README.md), [B41](../../../functional_block_connector_jst/example/example_0094/README.md), [B42](../../../functional_block_connector_jst/example/example_0095/README.md), [B43](../../../functional_block_connector_jst/example/example_0096/README.md), [B44](../../../functional_block_connector_jst/example/example_0128/README.md), [B45](../../../functional_block_connector_jst/example/example_0097/README.md), [B46](../../../functional_block_connector_jst/example/example_0129/README.md), [B47](../../../functional_block_connector_jst/example/example_0098/README.md), [B48](../../../functional_block_connector_jst/example/example_0099/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/README.md) | U4-DNP0 · 20 pads | [B49](../../../functional_block_connector_xbee/example/example_0003/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · POWER | [B50](../../../functional_block_input_switch/example/example_0530/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 0.1uF | [B51](../../../functional_block_power_supply_bypass/example/example_1388/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | JP5 · PROG | [B52](../../../functional_block_programming_debug_port/example/example_0030/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · RESET | [B53](../../../functional_block_programming_reset/example/example_0150/README.md) |
<!-- pattern-examples:end -->
