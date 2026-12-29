<!-- pattern-examples:start -->
# esp32 thing · example_0023

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=968dca)

[<img src="../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="968dca modules">](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md#inside-the-board)

Source · sparkfun · 968dca · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Auto reset](../../../../navigation/functional_block/programming/auto_reset/README.md) | Q2 · MBT3904DW1T1 | [B1](../../../functional_block_programming_auto_reset/example/example_0011/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U1 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0050/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 26MHz · 32.768kHz | [B3](../../../functional_block_clock_crystal/example/example_0148/README.md), [B4](../../../functional_block_clock_crystal/example/example_0149/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0727/README.md), [B7](../../../functional_block_indicator_activity/example/example_0728/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0285/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U2 · ESP3212<br>Local bypass C18 · Local bypass C20 · Local bypass C21 · Local bypass C22 · Local bypass C23 · Local bypass C25 | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0049/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3V<br>Input bypass C7 · Output bypass C10 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0120/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 3 × 4.7uF + 6 more | [B10](../../../functional_block_analog_capacitor/example/example_1408/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1409/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1410/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1411/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1412/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1413/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1414/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1415/README.md), [B18](../../../functional_block_analog_capacitor/example/example_1213/README.md), [B19](../../../functional_block_analog_capacitor/example/example_1544/README.md), [B20](../../../functional_block_analog_capacitor/example/example_1545/README.md), [B21](../../../functional_block_analog_capacitor/example/example_0901/README.md), [B22](../../../functional_block_analog_capacitor/example/example_0902/README.md), [B23](../../../functional_block_analog_capacitor/example/example_1416/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · BAT20J | [B24](../../../functional_block_analog_diode/example/example_0446/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 2.0k | [B25](../../../functional_block_analog_rail_bias/example/example_1610/README.md), [B26](../../../functional_block_analog_rail_bias/example/example_0943/README.md), [B27](../../../functional_block_analog_rail_bias/example/example_1611/README.md), [B28](../../../functional_block_analog_rail_bias/example/example_1612/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 27 · 20k | [B29](../../../functional_block_analog_resistor/example/example_0988/README.md), [B30](../../../functional_block_analog_resistor/example/example_0989/README.md), [B31](../../../functional_block_analog_resistor/example/example_0990/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B32](../../../functional_block_analog_transistor/example/example_0165/README.md) |
| [Antenna](../../../../navigation/functional_block/communication/antenna/README.md) | E1 · ANTENNA | [B33](../../../functional_block_communication_antenna/example/example_0003/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U4 · FT231XS | [B34](../../../functional_block_communication_usb_uart_ft231/example/example_0010/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-PAD-2-NC_BY_TRACE · JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | [B35](../../../functional_block_configuration_strap/example/example_0837/README.md), [B36](../../../functional_block_configuration_strap/example/example_0838/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B37](../../../functional_block_connector_battery/example/example_0069/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 20 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_2391/README.md), [B39](../../../functional_block_connector_header/example/example_2392/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP15 · USB_MICROB_PLUGCONN-11752 | [B40](../../../functional_block_connector_usb/example/example_0305/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BTN-0 | [B41](../../../functional_block_input_switch/example/example_0614/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · W25Q32FVSS | [B42](../../../functional_block_memory_flash/example/example_0051/README.md) |
| [3.3V_F rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 0.1uF | [B43](../../../functional_block_power_supply_bypass/example/example_1404/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × DNP | [B44](../../../functional_block_power_supply_inductor/example/example_0070/README.md), [B45](../../../functional_block_power_supply_inductor/example/example_0061/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B46](../../../functional_block_programming_reset/example/example_0179/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B47](../../../functional_block_protection_overcurrent/example/example_0061/README.md) |
<!-- pattern-examples:end -->
