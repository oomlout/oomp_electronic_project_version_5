<!-- pattern-examples:start -->
# Adafruit Sparkle Motion WLED Friend · example_0005

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a893dc)

[<img src="../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a893dc modules">](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md#inside-the-board)

Source · adafruit · a893dc · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/tps54202/README.md) | U$10 · TPS54202 | [B1](../../../functional_block_power_supply_switching_converter_tps54202/example/example_0001/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0134/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K Pack | [B3](../../../functional_block_configuration_resistor_network/example/example_0209/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0086/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · RED | [B5](../../../functional_block_indicator_activity/example/example_0236/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X4 · ESP32-MINI-1 | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0021/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) | U2 · NCP718ASN500T1G<br>Input bypass C5 · Input bypass C6 · Input bypass C7 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_vregsot23/example/example_0005/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 10uF · 1uF/50V | [B8](../../../functional_block_analog_capacitor/example/example_0376/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0377/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × PMEG3050 | [B10](../../../functional_block_analog_diode/example/example_0211/README.md), [B11](../../../functional_block_analog_diode/example/example_0212/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 14K | [B12](../../../functional_block_analog_rail_bias/example/example_0479/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0480/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0481/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 100 · 10 ohm + 2 more | [B15](../../../functional_block_analog_resistor/example/example_0243/README.md), [B16](../../../functional_block_analog_resistor/example/example_0244/README.md), [B17](../../../functional_block_analog_resistor/example/example_0245/README.md), [B18](../../../functional_block_analog_resistor/example/example_0246/README.md), [B19](../../../functional_block_analog_resistor/example/example_0247/README.md), [B20](../../../functional_block_analog_resistor/example/example_0248/README.md), [B21](../../../functional_block_analog_resistor/example/example_0249/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | AONR21307 · DUAL NPN | [B22](../../../functional_block_analog_transistor/example/example_0055/README.md), [B23](../../../functional_block_analog_transistor/example/example_0056/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC2 · ICS-43434 | [B24](../../../functional_block_audio_microphone/example/example_0014/README.md) |
| [Usb pd](../../../../navigation/functional_block/communication/usb_pd/README.md) | X3 · HUSB238 | [B25](../../../functional_block_communication_usb_pd/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch343/README.md) | IC1 · CH343P | [B26](../../../functional_block_communication_usb_uart_ch343/example/example_0003/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP3 · 2 × 3 · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_0830/README.md) |
| [Power and data · JST SH](../../../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | X2 · 3 pads · 1 mm | [B28](../../../functional_block_connector_jst/example/example_0052/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | X7 · 2.1mm 5A | [B29](../../../functional_block_connector_power_barrel/example/example_0004/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | JP1 · 9p 2.54mm Terminal | [B30](../../../functional_block_connector_terminal/example/example_0099/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X5 · USB Type C | [B31](../../../functional_block_connector_usb/example/example_0120/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B32](../../../functional_block_indicator_status/example/example_0174/README.md) |
| [Infrared](../../../../navigation/functional_block/input/infrared/README.md) | O1 · GENERIC_IR_RECV_IRM-H6XXT | [B33](../../../functional_block_input_infrared/example/example_0002/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 · SWITCH_SP3T_SMD_MSK13C01 | [B34](../../../functional_block_input_switch/example/example_0278/README.md), [B35](../../../functional_block_input_switch/example/example_0279/README.md), [B36](../../../functional_block_input_switch/example/example_0280/README.md) |
| [74lvc2](../../../../navigation/functional_block/level_translation/integrated/74lvc2/README.md) | 2 × 74LVC2G34GW | [B37](../../../functional_block_level_translation_integrated_74lvc2/example/example_0001/README.md), [B38](../../../functional_block_level_translation_integrated_74lvc2/example/example_0002/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 10uF | [B39](../../../functional_block_power_supply_bypass/example/example_0599/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0600/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0601/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0602/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 1uF/50V | [B43](../../../functional_block_power_supply_bypass/example/example_0603/README.md) |
| [+24V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 22uF/25V | [B44](../../../functional_block_power_supply_bypass/example/example_0604/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0605/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 10K | [B46](../../../functional_block_programming_reset_bias/example/example_0052/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | PTC1 · 2920L500/30GR | [B47](../../../functional_block_protection_fuse/example/example_0008/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TESTPOINTROUND1.5MM | [B48](../../../functional_block_test_contact/example/example_0276/README.md), [B49](../../../functional_block_test_contact/example/example_0277/README.md), [B50](../../../functional_block_test_contact/example/example_0278/README.md), [B51](../../../functional_block_test_contact/example/example_0279/README.md) |
<!-- pattern-examples:end -->
