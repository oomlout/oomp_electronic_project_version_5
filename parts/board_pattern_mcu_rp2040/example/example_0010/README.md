<!-- pattern-examples:start -->
# Adafruit Feather RP2040 DVI · example_0010

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cf6f1)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4cf6f1 modules">](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/README.md#inside-the-board)

Source · adafruit · 4cf6f1 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_dvi_pcb_adafruit_feather_rp2040_dvi_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C20 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0009/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0240/README.md) |
| [Divider](../../../../navigation/functional_block/level_translation/divider/README.md) | R16 · 100K | [B2](../../../functional_block_level_translation_divider/example/example_0001/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 220 Pack | [B4](../../../functional_block_configuration_resistor_network/example/example_0221/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0222/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B6](../../../functional_block_indicator_activity/example/example_0114/README.md), [B7](../../../functional_block_indicator_activity/example/example_0115/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B8](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0017/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC1 · RP2040_QFN56<br>Local bypass C18 · Local bypass C6 · Local bypass C7 · Local bypass C8 | [B9](../../../functional_block_controller_microcontroller_rp2040/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C15 · Output bypass C4 | [B10](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10uF · 2 × 22pF + 1 more | [B11](../../../functional_block_analog_capacitor/example/example_0393/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0393/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0150/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0151/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0152/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 1N4148 · PMEG2020AEA | [B16](../../../functional_block_analog_diode/example/example_0094/README.md), [B17](../../../functional_block_analog_diode/example/example_0095/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 2 × 5.1K | [B18](../../../functional_block_analog_rail_bias/example/example_0242/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0243/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0244/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0245/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 10K · 2 × 1K | [B22](../../../functional_block_analog_resistor/example/example_0136/README.md), [B23](../../../functional_block_analog_resistor/example/example_0137/README.md), [B24](../../../functional_block_analog_resistor/example/example_0138/README.md), [B25](../../../functional_block_analog_resistor/example/example_0139/README.md), [B26](../../../functional_block_analog_resistor/example/example_0140/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG3415UFY | [B27](../../../functional_block_analog_transistor/example/example_0019/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz/12pF | [B28](../../../functional_block_clock_crystal/example/example_0025/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series_resistor/README.md) | 2 × 22 ohm | [B29](../../../functional_block_communication_usb_series_resistor/example/example_0005/README.md), [B30](../../../functional_block_communication_usb_series_resistor/example/example_0006/README.md) |
| [Hdmi](../../../../navigation/functional_block/connector/hdmi/README.md) | X2 · 47151-0001 | [B31](../../../functional_block_connector_hdmi/example/example_0002/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B32](../../../functional_block_connector_header/example/example_0417/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B33](../../../functional_block_connector_header/example/example_0418/README.md), [B34](../../../functional_block_connector_header/example/example_0419/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B35](../../../functional_block_connector_jst/example/example_0009/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B36](../../../functional_block_connector_usb/example/example_0055/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B37](../../../functional_block_indicator_status/example/example_0136/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B38](../../../functional_block_input_switch/example/example_0143/README.md), [B39](../../../functional_block_input_switch/example/example_0144/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/qspi/README.md) | U1 · 8MB QSPI | [B40](../../../functional_block_memory_flash_qspi/example/example_0002/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 3 × 1uF + 1 more | [B41](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0577/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0375/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0375/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0375/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B50](../../../functional_block_programming_reset_bias/example/example_0026/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 · TESTPOINTROUND1.5MMNO | [B51](../../../functional_block_test_contact/example/example_0051/README.md), [B52](../../../functional_block_test_contact/example/example_0140/README.md), [B53](../../../functional_block_test_contact/example/example_0141/README.md) |
<!-- pattern-examples:end -->
