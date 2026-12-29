<!-- pattern-examples:start -->
# UBW32 MX460 · example_0001

[board_pattern_mcu_pic32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5877c0)

[<img src="../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5877c0 modules">](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/README.md#inside-the-board)

Source · sparkfun · 5877c0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ubw32_hardware_ubw32_mx460_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 8MHz · 32.768KHz | [B1](../../../functional_block_clock_crystal/example/example_0110/README.md), [B2](../../../functional_block_clock_crystal/example/example_0111/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · BLUE | [B3](../../../functional_block_indicator_status_power/example/example_0223/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · RED + 2 more | [B4](../../../functional_block_indicator_activity/example/example_0556/README.md), [B5](../../../functional_block_indicator_activity/example/example_0557/README.md), [B6](../../../functional_block_indicator_activity/example/example_0558/README.md), [B7](../../../functional_block_indicator_activity/example/example_0559/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/pic32mx460/README.md) | U1 · PIC32MX460F512L TQFP100<br>Local bypass C11 (inferred) · Local bypass C7 (inferred) | [B8](../../../functional_block_controller_microcontroller_pic32mx460/example/example_0001/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1305/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · 3.3V | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0069/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · 5V | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0070/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B11](../../../functional_block_analog_capacitor/example/example_1070/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1071/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · DIODESMA | [B13](../../../functional_block_analog_diode/example/example_0414/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K · 2 × 240 + 2 more | [B14](../../../functional_block_analog_rail_bias/example/example_1269/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1270/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1271/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1272/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1273/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1274/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1275/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1276/README.md) |
| [Contact](../../../../navigation/functional_block/connector/unclassified/jst/README.md) | J2 · 4 pads | [B22](../../../functional_block_connector_contact/example/example_0169/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | GND0 · 1 pads | [B23](../../../functional_block_connector_header/example/example_1440/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | 2 × 1 pads | [B24](../../../functional_block_connector_header/example/example_2235/README.md), [B25](../../../functional_block_connector_header/example/example_1887/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J1 · 2 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1888/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1889/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | J6 · 5 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_1890/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 40 pads · 2.54 mm · 8 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1891/README.md), [B30](../../../functional_block_connector_header/example/example_1892/README.md), [B31](../../../functional_block_connector_header/example/example_1893/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | USB-A-S · USB-MINIB | [B32](../../../functional_block_connector_usb/example/example_0256/README.md), [B33](../../../functional_block_connector_usb/example/example_0257/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × TAC_SWITCHSND · AYZ0202 | [B34](../../../functional_block_input_switch/example/example_0523/README.md), [B35](../../../functional_block_input_switch/example/example_0524/README.md), [B36](../../../functional_block_input_switch/example/example_0525/README.md), [B37](../../../functional_block_input_switch/example/example_0526/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 1uF | [B38](../../../functional_block_power_supply_bypass/example/example_1220/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_1305/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_1096/README.md) |
| [VIN_RAW rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B44](../../../functional_block_power_supply_bypass/example/example_1094/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 1uF | [B45](../../../functional_block_power_supply_bypass/example/example_1095/README.md) |
| [5V_ALT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1uF | [B47](../../../functional_block_power_supply_bypass/example/example_1097/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 1uF | [B48](../../../functional_block_power_supply_bypass/example/example_1098/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 250mA PTC Fuse | [B49](../../../functional_block_programming_reset/example/example_0147/README.md) |
<!-- pattern-examples:end -->
