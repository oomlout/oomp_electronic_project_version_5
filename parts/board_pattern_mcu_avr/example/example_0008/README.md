<!-- pattern-examples:start -->
# ATmega128 RFA1 Dev Board · example_0008

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1832cb)

[<img src="../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1832cb modules">](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md#inside-the-board)

Source · sparkfun · 1832cb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN | [B1](../../../functional_block_indicator_activity/example/example_0402/README.md), [B2](../../../functional_block_indicator_activity/example/example_0403/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0174/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega128rfa1/README.md) | U1 · ATMEGA128RFA1 | [B4](../../../functional_block_controller_microcontroller_atmega128rfa1/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · LM1117 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0043/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 0.75pF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0832/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0833/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0834/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 240 · 390 | [B9](../../../functional_block_analog_rail_bias/example/example_0946/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0947/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 16MHz · 32.768kHz | [B11](../../../functional_block_clock_crystal/example/example_0089/README.md), [B12](../../../functional_block_clock_crystal/example/example_0090/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | 4 × 12pF | [B13](../../../functional_block_clock_load_capacitor/example/example_0015/README.md), [B14](../../../functional_block_clock_load_capacitor/example/example_0016/README.md), [B15](../../../functional_block_clock_load_capacitor/example/example_0017/README.md), [B16](../../../functional_block_clock_load_capacitor/example/example_0018/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERTRACE | [B17](../../../functional_block_configuration_strap/example/example_0513/README.md), [B18](../../../functional_block_configuration_strap/example/example_0514/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | J2 · 32 pads · 2.54 mm | [B19](../../../functional_block_connector_arduino/example/example_0032/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP9 · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_contact/example/example_0126/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J1 · 2 × 3 · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_1494/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1978/README.md), [B23](../../../functional_block_connector_header/example/example_1496/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP7 · 2 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_1495/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 6 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_1497/README.md), [B26](../../../functional_block_connector_header/example/example_1498/README.md) |
| [Jst](../../../../navigation/functional_block/connector/unclassified/jst/2_mm/README.md) | JP6 · 2 pads · 2 mm | [B27](../../../functional_block_connector_jst/example/example_0087/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J3 · POWER_JACKPTH_LOCK | [B28](../../../functional_block_connector_power_barrel/example/example_0009/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | JP8 · M023.5MM-NO_SILK | [B29](../../../functional_block_connector_terminal/example/example_0163/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SWITCH-MOMENTARY-2SMD · SWITCH-SPST-SMD-A | [B30](../../../functional_block_input_switch/example/example_0461/README.md), [B31](../../../functional_block_input_switch/example/example_0462/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B32](../../../functional_block_power_supply_bypass/example/example_0976/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_1123/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 1uF · 10uF | [B33](../../../functional_block_power_supply_bypass/example/example_0957/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0978/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0978/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0978/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 1uF | [B35](../../../functional_block_power_supply_bypass/example/example_0977/README.md) |
| [DVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1uF | [B37](../../../functional_block_power_supply_bypass/example/example_0979/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10k | [B40](../../../functional_block_programming_reset_bias/example/example_0086/README.md) |
| [Antenna](../../../../navigation/functional_block/rf/antenna/README.md) | A1 · ANTENNA2SMD5 | [B41](../../../functional_block_rf_antenna/example/example_0004/README.md) |
| [Balun](../../../../navigation/functional_block/rf/balun/README.md) | B1 · 748421245 | [B42](../../../functional_block_rf_balun/example/example_0001/README.md) |
| [Matching link](../../../../navigation/functional_block/rf/matching_link/README.md) | 2 × JUMP | [B43](../../../functional_block_rf_matching_link/example/example_0005/README.md), [B44](../../../functional_block_rf_matching_link/example/example_0006/README.md) |
<!-- pattern-examples:end -->
