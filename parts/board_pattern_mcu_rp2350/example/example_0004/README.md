<!-- pattern-examples:start -->
# Adafruit Feather RP2350 · example_0004

[board_pattern_mcu_rp2350](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f46aa4)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f46aa4 modules">](../../../oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/README.md#inside-the-board)

Source · adafruit · f46aa4 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_rp2350_pcb_adafruit_feather_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0034/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0197/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B3](../../../functional_block_indicator_activity/example/example_0337/README.md), [B4](../../../functional_block_indicator_activity/example/example_0338/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R16 · 10K | [B5](../../../functional_block_communication_i2c_pullups/example/example_0080/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2350/README.md) | X2 · DNP | [B6](../../../functional_block_controller_microcontroller_rp2350/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C14 · Output bypass C15 · Output bypass C4 | [B7](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0009/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 15pF · 2 × 2.2uF + 1 more | [B8](../../../functional_block_analog_capacitor/example/example_0566/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0570/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0567/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0568/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0569/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · PMEG2020AEA | [B13](../../../functional_block_analog_diode/example/example_0290/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K · 2 × 5.1K + 2 more | [B14](../../../functional_block_analog_rail_bias/example/example_0686/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0687/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0688/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0689/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0690/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0691/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0692/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 2 × 27 ohm + 1 more | [B21](../../../functional_block_analog_resistor/example/example_0334/README.md), [B22](../../../functional_block_analog_resistor/example/example_0335/README.md), [B23](../../../functional_block_analog_resistor/example/example_0336/README.md), [B24](../../../functional_block_analog_resistor/example/example_0337/README.md), [B25](../../../functional_block_analog_resistor/example/example_0338/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415UFY | [B26](../../../functional_block_analog_transistor/example/example_0088/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz/10pF/50ohm | [B27](../../../functional_block_clock_crystal/example/example_0063/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPERCLOSED | [B28](../../../functional_block_configuration_strap/example/example_0397/README.md) |
| [Flex](../../../../navigation/functional_block/connector/flex/README.md) | CN2 · 22p TOPCONTACT 0.5mm FPC | [B29](../../../functional_block_connector_flex/example/example_0012/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_1221/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B31](../../../functional_block_connector_jst/example/example_0078/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B32](../../../functional_block_connector_usb/example/example_0162/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B33](../../../functional_block_indicator_status/example/example_0352/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B34](../../../functional_block_input_switch/example/example_0405/README.md), [B35](../../../functional_block_input_switch/example/example_0406/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/qspi/README.md) | U1 · 8MB QSPI | [B36](../../../functional_block_memory_flash_qspi/example/example_0005/README.md) |
| [Ram](../../../../navigation/functional_block/memory/ram/README.md) | U4 · DNP | [B37](../../../functional_block_memory_ram/example/example_0003/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 1uF · 2 × 0.1uF + 2 more | [B38](../../../functional_block_power_supply_bypass/example/example_0774/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0775/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0777/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0778/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0780/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0781/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0782/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C20 · 10uF | [B40](../../../functional_block_power_supply_bypass/example/example_0776/README.md) |
| [1.2V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 10uF_0603 | [B43](../../../functional_block_power_supply_bypass/example/example_0779/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · DFE252012F-3R3M=P2 | [B47](../../../functional_block_power_supply_inductor/example/example_0024/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | DEBUG0 · JST_SH3 | [B48](../../../functional_block_programming_debug_port/example/example_0016/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R21 · 10K | [B49](../../../functional_block_programming_reset_bias/example/example_0074/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TESTPOINTROUND1MM · 2 × TPB1,27 + 1 more | [B50](../../../functional_block_test_contact/example/example_0417/README.md), [B51](../../../functional_block_test_contact/example/example_0418/README.md), [B52](../../../functional_block_test_contact/example/example_0419/README.md), [B53](../../../functional_block_test_contact/example/example_0420/README.md), [B54](../../../functional_block_test_contact/example/example_0421/README.md) |
<!-- pattern-examples:end -->
