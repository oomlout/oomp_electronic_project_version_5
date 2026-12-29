<!-- pattern-examples:start -->
# Adafruit Feather M4 Express CAN · example_0017

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abf90f)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/oomp_normalized/presentation/module_square.svg" width="540" alt="abf90f modules">](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/README.md#inside-the-board)

Source · adafruit · abf90f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_m4_can_pcb_adafruit_feather_m4_express_can_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0025/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/termination/README.md) | R10 · 60 ohm | [B2](../../../functional_block_communication_can_termination/example/example_0002/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R9 · 100K | [B3](../../../functional_block_configuration_resistor_network/example/example_0212/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0246/README.md), [B5](../../../functional_block_indicator_activity/example/example_0247/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd51j/README.md) | U$14 · ATSAMD51J | [B6](../../../functional_block_controller_microcontroller_atsamd51j/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C11 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0033/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 1uF · 2 × 10uF + 2 more | [B8](../../../functional_block_analog_capacitor/example/example_0258/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0393/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0071/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0262/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0175/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0259/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0394/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0395/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0396/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B17](../../../functional_block_analog_diode/example/example_0069/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 2 × 5.1K | [B18](../../../functional_block_analog_rail_bias/example/example_0349/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0350/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R3 · 10K | [B22](../../../functional_block_analog_resistor/example/example_0191/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG341 | [B23](../../../functional_block_analog_transistor/example/example_0036/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X2 · 32.768 | [B24](../../../functional_block_clock_crystal/example/example_0048/README.md) |
| [Can](../../../../navigation/functional_block/communication/can/transceiver/README.md) | IC1 · TCAN1051HGV | [B25](../../../functional_block_communication_can_transceiver/example/example_0003/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPERCLOSED | [B26](../../../functional_block_configuration_strap/example/example_0121/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_0420/README.md), [B28](../../../functional_block_connector_header/example/example_0649/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B29](../../../functional_block_connector_jst/example/example_0053/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | X4 · 3.5mm | [B30](../../../functional_block_connector_terminal/example/example_0068/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B31](../../../functional_block_connector_usb/example/example_0063/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B3535 | [B32](../../../functional_block_indicator_status/example/example_0180/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B33](../../../functional_block_input_switch/example/example_0324/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/qspi/README.md) | U1 · 2MB Flash | [B34](../../../functional_block_memory_flash_qspi/example/example_0004/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 10uF | [B35](../../../functional_block_power_supply_bypass/example/example_0472/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 1uF · 10uF | [B36](../../../functional_block_power_supply_bypass/example/example_0577/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0711/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10µF | [B37](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Charge pump](../../../../navigation/functional_block/power_supply/charge_pump/README.md) | IC3 · AP3602 | [B40](../../../functional_block_power_supply_charge_pump/example/example_0014/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L2 · 10uH | [B41](../../../functional_block_power_supply_inductor/example/example_0016/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R4 · 10K | [B42](../../../functional_block_programming_reset_bias/example/example_0037/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TESTPOINTROUND1.5MM · 2 × TPB1,27 | [B43](../../../functional_block_test_contact/example/example_0358/README.md), [B44](../../../functional_block_test_contact/example/example_0359/README.md), [B45](../../../functional_block_test_contact/example/example_0071/README.md), [B46](../../../functional_block_test_contact/example/example_0072/README.md) |
<!-- pattern-examples:end -->
