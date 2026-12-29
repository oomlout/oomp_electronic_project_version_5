<!-- pattern-examples:start -->
# Spark Fun Blynk Board ESP8266 · example_0001

[board_pattern_mcu_esp8266](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=73e883)

[<img src="../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/presentation/module_square.svg" width="540" alt="73e883 modules">](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md#inside-the-board)

Source · sparkfun · 73e883 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0051/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | JP10 · DNP | [B2](../../../functional_block_connector_sew_tab/example/example_0038/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R15 · 4.7K | [B3](../../../functional_block_communication_i2c_pullups/example/example_0214/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0618/README.md), [B6](../../../functional_block_indicator_activity/example/example_0619/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D5 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0252/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp8266/README.md) | U2 · ESP8266<br>Local bypass C2 | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3V<br>Input bypass C7 · Output bypass C10 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0103/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/si7021/README.md) | U6 · SI7021<br>Local bypass C18 | [B9](../../../functional_block_sensor_environmental_si7021/example/example_0004/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/README.md) | IC1 · LMV358 | [B10](../../../functional_block_analog_amplifier/example/example_0023/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 4.7uF · 2 × 47pF + 2 more | [B11](../../../functional_block_analog_capacitor/example/example_1212/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1213/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1213/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1214/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1215/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1216/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1217/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · BAT20J | [B18](../../../functional_block_analog_diode/example/example_0446/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10K · 12k | [B19](../../../functional_block_analog_rail_bias/example/example_1435/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0927/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1436/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1437/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0926/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1438/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10K · 2 × 27 + 2 more | [B25](../../../functional_block_analog_resistor/example/example_0853/README.md), [B26](../../../functional_block_analog_resistor/example/example_0854/README.md), [B27](../../../functional_block_analog_resistor/example/example_0855/README.md), [B28](../../../functional_block_analog_resistor/example/example_0856/README.md), [B29](../../../functional_block_analog_resistor/example/example_0857/README.md), [B30](../../../functional_block_analog_resistor/example/example_0858/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × MMBT2222A · 2.5A/30V | [B31](../../../functional_block_analog_transistor/example/example_0165/README.md), [B32](../../../functional_block_analog_transistor/example/example_0236/README.md), [B33](../../../functional_block_analog_transistor/example/example_0237/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 26MHz | [B34](../../../functional_block_clock_crystal/example/example_0127/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | 2 × 10pF | [B35](../../../functional_block_clock_load_capacitor/example/example_0019/README.md), [B36](../../../functional_block_clock_load_capacitor/example/example_0020/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U4 · FT231XS-U<br>Local bypass C16 (inferred) | [B37](../../../functional_block_communication_usb_uart_ft231/example/example_0007/README.md), [B61](../../../functional_block_power_supply_bypass/example/example_1159/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ3 · WS2812-VCC | [B38](../../../functional_block_configuration_strap/example/example_0745/README.md) |
| [Data only · JST](../../../../navigation/functional_block/connector/data/jst/2_mm/README.md) | JP14 · 3 pads · 2 mm | [B39](../../../functional_block_connector_contact/example/example_0271/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/2_mm/README.md) | JP29 · 4 pads · 2 mm | [B40](../../../functional_block_connector_contact/example/example_0272/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 · 2 pads · 2 mm | [B41](../../../functional_block_connector_contact/example/example_0273/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 5 × 1 pads | [B42](../../../functional_block_connector_header/example/example_2091/README.md), [B46](../../../functional_block_connector_header/example/example_2095/README.md), [B49](../../../functional_block_connector_header/example/example_2098/README.md), [B50](../../../functional_block_connector_header/example/example_2099/README.md), [B55](../../../functional_block_connector_header/example/example_2104/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | 5 × 1 pads | [B43](../../../functional_block_connector_header/example/example_2092/README.md), [B44](../../../functional_block_connector_header/example/example_2093/README.md), [B45](../../../functional_block_connector_header/example/example_2094/README.md), [B47](../../../functional_block_connector_header/example/example_2096/README.md), [B48](../../../functional_block_connector_header/example/example_2097/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | 2 × 1 pads | [B51](../../../functional_block_connector_header/example/example_2100/README.md), [B53](../../../functional_block_connector_header/example/example_2102/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP30 · 4 pads · 2.54 mm | [B52](../../../functional_block_connector_header/example/example_2101/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | JP7 · 1 pads | [B54](../../../functional_block_connector_header/example/example_2103/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP15 · USB | [B56](../../../functional_block_connector_usb/example/example_0277/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D4 · WS2812 | [B57](../../../functional_block_indicator_status/example/example_0395/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · GP0 | [B58](../../../functional_block_input_switch/example/example_0556/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · W25Q32FVSS<br>Local bypass C17 (inferred) | [B59](../../../functional_block_memory_flash/example/example_0048/README.md), [B62](../../../functional_block_power_supply_bypass/example/example_0982/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C11 · 0.1uF | [B60](../../../functional_block_power_supply_bypass/example/example_1181/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B63](../../../functional_block_power_supply_bypass/example/example_0982/README.md), [B64](../../../functional_block_power_supply_bypass/example/example_0982/README.md), [B65](../../../functional_block_power_supply_bypass/example/example_0968/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × DNP | [B66](../../../functional_block_power_supply_inductor/example/example_0040/README.md), [B67](../../../functional_block_power_supply_inductor/example/example_0061/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R10 · 10K | [B68](../../../functional_block_programming_reset_bias/example/example_0084/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B69](../../../functional_block_protection_overcurrent/example/example_0064/README.md) |
| [Antenna](../../../../navigation/functional_block/rf/antenna/README.md) | E1 · ANTENNATRACE | [B70](../../../functional_block_rf_antenna/example/example_0005/README.md) |
<!-- pattern-examples:end -->
