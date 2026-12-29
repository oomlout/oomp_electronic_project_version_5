<!-- pattern-examples:start -->
# UBW32 MX460 · example_0002

[board_pattern_mcu_pic32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ubw32_ubw32_mx460_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a32209)

[<img src="../../../oomp_project_github_sparkfun_ubw32_ubw32_mx460_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a32209 modules">](../../../oomp_project_github_sparkfun_ubw32_ubw32_mx460_current/README.md#inside-the-board)

Source · sparkfun · a32209 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ubw32_ubw32_mx460_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 8MHz · 32.768KHz | [B1](../../../functional_block_clock_crystal/example/example_0157/README.md), [B2](../../../functional_block_clock_crystal/example/example_0158/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · BLUE | [B3](../../../functional_block_indicator_status_power/example/example_0223/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · RED + 2 more | [B4](../../../functional_block_indicator_activity/example/example_0761/README.md), [B5](../../../functional_block_indicator_activity/example/example_0762/README.md), [B6](../../../functional_block_indicator_activity/example/example_0763/README.md), [B7](../../../functional_block_indicator_activity/example/example_0764/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/pic32mx460/README.md) | U1 · PIC32MX460F512L TQFP100<br>Local bypass C11 (inferred) · Local bypass C7 (inferred) | [B8](../../../functional_block_controller_microcontroller_pic32mx460/example/example_0002/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1305/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0069/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · 5V | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0099/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10uF · 0.1uF | [B11](../../../functional_block_analog_capacitor/example/example_1070/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1428/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1071/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · DIODESMA | [B14](../../../functional_block_analog_diode/example/example_0503/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K · 2 × 240 + 2 more | [B15](../../../functional_block_analog_rail_bias/example/example_1655/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1656/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1657/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1658/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1273/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1659/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1275/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1276/README.md) |
| [Contact](../../../../navigation/functional_block/connector/unclassified/jst/README.md) | J2 · 4 pads | [B23](../../../functional_block_connector_contact/example/example_0169/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 40 pads · 2.54 mm · 8 pads · 2.54 mm | [B24](../../../functional_block_connector_contact/example/example_0360/README.md), [B25](../../../functional_block_connector_contact/example/example_0361/README.md), [B32](../../../functional_block_connector_header/example/example_2457/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | GND0 · 1 pads | [B26](../../../functional_block_connector_header/example/example_1440/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | 2 × 1 pads | [B27](../../../functional_block_connector_header/example/example_2235/README.md), [B28](../../../functional_block_connector_header/example/example_1887/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J1 · 2 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1888/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2455/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | J6 · 5 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2456/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | USB-A-S · USB-MINIB | [B33](../../../functional_block_connector_usb/example/example_0310/README.md), [B34](../../../functional_block_connector_usb/example/example_0311/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × TAC_SWITCHSND · AYZ0202 | [B35](../../../functional_block_input_switch/example/example_0628/README.md), [B36](../../../functional_block_input_switch/example/example_0629/README.md), [B37](../../../functional_block_input_switch/example/example_0630/README.md), [B38](../../../functional_block_input_switch/example/example_0631/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 1uF | [B39](../../../functional_block_power_supply_bypass/example/example_1220/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1096/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 1uF | [B45](../../../functional_block_power_supply_bypass/example/example_1095/README.md) |
| [/5V_ALT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1uF | [B47](../../../functional_block_power_supply_bypass/example/example_1244/README.md) |
| [/VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 1uF | [B48](../../../functional_block_power_supply_bypass/example/example_1245/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 250mA PTC Fuse | [B49](../../../functional_block_programming_reset/example/example_0147/README.md) |
<!-- pattern-examples:end -->
