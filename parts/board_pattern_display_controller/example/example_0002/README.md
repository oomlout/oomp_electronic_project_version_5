<!-- pattern-examples:start -->
# Adafruit Py Portal Pynt · example_0002

[board_pattern_display_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c8c5a)

[<img src="../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="9c8c5a modules">](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md#inside-the-board)

Source · adafruit · 9c8c5a · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Backlight](../../../../navigation/functional_block/display/backlight/README.md) | Q1 · MMBT2222 | [B1](../../../functional_block_display_backlight/example/example_0008/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 100 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0186/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0187/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B4](../../../functional_block_indicator_activity/example/example_0222/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q4 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0036/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd51j20/README.md) | U$2 · ATSAMD51J20 | [B6](../../../functional_block_controller_microcontroller_atsamd51j20/example/example_0002/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/README.md) | U$55 · DISP_LCD_240X320_50PIN-2.4IN | [B7](../../../functional_block_display_panel/example/example_0029/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U1 · AP2112-3.3<br>Input bypass C2 · Input bypass C20 · Output bypass C11 · Output bypass C13 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0030/README.md) |
| [Light](../../../../navigation/functional_block/sensor/light/README.md) | U4 · ALS-PT21 | [B9](../../../functional_block_sensor_light/example/example_0005/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · .1u + 2 more | [B10](../../../functional_block_analog_capacitor/example/example_0352/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0353/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0354/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0355/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0356/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3.6V | [B15](../../../functional_block_analog_diode/example/example_0201/README.md), [B16](../../../functional_block_analog_diode/example/example_0202/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10K · 47K | [B17](../../../functional_block_analog_rail_bias/example/example_0442/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0443/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0444/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0445/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0446/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0447/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 47K | [B23](../../../functional_block_analog_resistor/example/example_0225/README.md), [B24](../../../functional_block_analog_resistor/example/example_0226/README.md), [B25](../../../functional_block_analog_resistor/example/example_0227/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | IC2 · PAM8301 | [B26](../../../functional_block_audio_amplifier/example/example_0026/README.md) |
| [Speaker](../../../../navigation/functional_block/audio/speaker/README.md) | SP1 · 7.5mm SPK | [B27](../../../functional_block_audio_speaker/example/example_0006/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U3 · NINA-W102<br>Local bypass C21 (inferred) | [B28](../../../functional_block_communication_radio/example/example_0003/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0559/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPERCLOSED · SOLDERJUMPER_2WAY | [B29](../../../functional_block_configuration_strap/example/example_0224/README.md), [B30](../../../functional_block_configuration_strap/example/example_0225/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X3 · 2 × 5 · 1.27 mm | [B31](../../../functional_block_connector_header_swd/example/example_0006/README.md) |
| [I²C · JST PH](../../../../navigation/functional_block/connector/i2c/jst/ph/2_mm/README.md) | I2C0 · 4 pads · 2 mm | [B32](../../../functional_block_connector_i2c/example/example_0007/README.md) |
| [Power and data · JST PH](../../../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | 2 × 3 pads · 2 mm | [B33](../../../functional_block_connector_jst/example/example_0044/README.md), [B34](../../../functional_block_connector_jst/example/example_0045/README.md) |
| [Speaker](../../../../navigation/functional_block/connector/speaker/README.md) | CON1 · CON_MOLEX_2P | [B35](../../../functional_block_connector_speaker/example/example_0006/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X4 · microUSB | [B36](../../../functional_block_connector_usb/example/example_0110/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | RESET0 · EVQQ 6mm | [B37](../../../functional_block_input_switch/example/example_0252/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B3535 | [B38](../../../functional_block_lighting_addressable_led_ws2812/example/example_0069/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74AHC1G125<br>Local bypass C12 (inferred) | [B39](../../../functional_block_logic_buffer/example/example_0016/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0552/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U2 · GD25Q64 | [B40](../../../functional_block_memory_flash/example/example_0024/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · microSD | [B41](../../../functional_block_memory_removable/example/example_0037/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10uF · 3 × .1u + 1 more | [B43](../../../functional_block_power_supply_bypass/example/example_0553/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0554/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0555/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0556/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_0557/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0558/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_0560/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0561/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0562/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B53](../../../functional_block_power_supply_bypass/example/example_0563/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C7 · 10uF | [B54](../../../functional_block_power_supply_bypass/example/example_0564/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | 2 × 10K | [B55](../../../functional_block_programming_reset_bias/example/example_0044/README.md), [B56](../../../functional_block_programming_reset_bias/example/example_0045/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | PTC1 · 500mA | [B57](../../../functional_block_protection_fuse/example/example_0007/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/README.md) | IC3 · ATECCX08 | [B58](../../../functional_block_security_authentication/example/example_0003/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MM | [B59](../../../functional_block_test_contact/example/example_0267/README.md), [B60](../../../functional_block_test_contact/example/example_0268/README.md), [B61](../../../functional_block_test_contact/example/example_0269/README.md) |
<!-- pattern-examples:end -->
