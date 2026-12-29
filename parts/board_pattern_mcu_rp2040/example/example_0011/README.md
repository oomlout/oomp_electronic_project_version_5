<!-- pattern-examples:start -->
# Adafruit Feather RP2040 Adalogger · example_0011

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/oomp_normalized/presentation/module_square.svg" width="540" alt="52d1e8 modules">](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md#inside-the-board)

Source · adafruit · 52d1e8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz/12pF | [B1](../../../functional_block_clock_crystal/example/example_0026/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U1 · 8MB QSPI | [B2](../../../functional_block_memory_flash/example/example_0016/README.md) |
| [USB Type C](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B3](../../../functional_block_connector_usb/example/example_0062/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C20 | [B4](../../../functional_block_battery_charger_mcp73831/example/example_0010/README.md) |
| [Input](../../../../navigation/functional_block/power_supply/input/README.md) | Q3 · DMG3415UFY | [B5](../../../functional_block_power_supply_input/example/example_0001/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X2 · MicroSD | [B6](../../../functional_block_memory_removable/example/example_0023/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B7](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B8](../../../functional_block_indicator_activity/example/example_0328/README.md), [B9](../../../functional_block_indicator_activity/example/example_0329/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC1 · RP2040_QFN56<br>Local bypass C18 · Local bypass C6 · Local bypass C7 · Local bypass C8 | [B10](../../../functional_block_controller_microcontroller_rp2040/example/example_0011/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C15 · Output bypass C4 | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C1 · 10uF/16V | [B12](../../../functional_block_analog_capacitor/example/example_0539/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R3 · 10K | [B13](../../../functional_block_analog_resistor/example/example_0138/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B14](../../../functional_block_connector_battery/example/example_0014/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1257/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED1 · WS2812B_SK6805_1515 | [B16](../../../functional_block_indicator_addressable_led/example/example_0020/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 3 × 1uF/25V + 1 more | [B17](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0759/README.md), [B22](../../../functional_block_power_supply_bypass/example/example_0760/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0760/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0760/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · RKB2 | [B25](../../../functional_block_programming_reset/example/example_0037/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B26](../../../functional_block_programming_reset_bias/example/example_0010/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 · TESTPOINTROUND1.5MMNO | [B27](../../../functional_block_test_contact/example/example_0051/README.md), [B28](../../../functional_block_test_contact/example/example_0140/README.md), [B29](../../../functional_block_test_contact/example/example_0141/README.md) |
<!-- pattern-examples:end -->
