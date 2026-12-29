<!-- pattern-examples:start -->
# Adafruit Feather STM32 F405 Express · example_0003

[board_pattern_mcu_stm32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c696e)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8c696e modules">](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/README.md#inside-the-board)

Source · adafruit · 8c696e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0018/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0204/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 100K · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0161/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0162/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B5](../../../functional_block_indicator_activity/example/example_0160/README.md), [B6](../../../functional_block_indicator_activity/example/example_0119/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/stm32f405r/README.md) | U$3 · STM32F405R | [B7](../../../functional_block_controller_microcontroller_stm32f405r/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C8 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0024/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 10µF · 2 × 0.1uF + 1 more | [B9](../../../functional_block_analog_capacitor/example/example_0316/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0317/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0318/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0319/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0071/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0320/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0321/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR054 | [B16](../../../functional_block_analog_diode/example/example_0175/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K · 2 × 5.1K | [B17](../../../functional_block_analog_rail_bias/example/example_0396/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0397/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R3 · 10K | [B21](../../../functional_block_analog_resistor/example/example_0191/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3405 | [B22](../../../functional_block_analog_transistor/example/example_0045/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 12mhz · 32.768 | [B23](../../../functional_block_clock_crystal/example/example_0041/README.md), [B24](../../../functional_block_clock_crystal/example/example_0042/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | C2 · 22pF | [B25](../../../functional_block_clock_load_capacitor/example/example_0011/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_0699/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X3 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header/example/example_0700/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B28](../../../functional_block_connector_jst/example/example_0031/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB_C | [B29](../../../functional_block_connector_usb/example/example_0099/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B3535 | [B30](../../../functional_block_indicator_status/example/example_0157/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B31](../../../functional_block_input_switch/example/example_0324/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/spi/README.md) | U1 · 25Q16 | [B32](../../../functional_block_memory_flash_spi/example/example_0001/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X5 · MICROSD | [B33](../../../functional_block_memory_removable/example/example_0032/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 6 × 1uF · 10uF | [B34](../../../functional_block_power_supply_bypass/example/example_0577/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0711/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0711/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10µF | [B35](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB2 · ferrite | [B42](../../../functional_block_power_supply_ferrite/example/example_0073/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MM · 2 × TPB1,27 | [B43](../../../functional_block_test_contact/example/example_0359/README.md), [B44](../../../functional_block_test_contact/example/example_0358/README.md), [B45](../../../functional_block_test_contact/example/example_0254/README.md), [B46](../../../functional_block_test_contact/example/example_0071/README.md), [B47](../../../functional_block_test_contact/example/example_0072/README.md) |
<!-- pattern-examples:end -->
