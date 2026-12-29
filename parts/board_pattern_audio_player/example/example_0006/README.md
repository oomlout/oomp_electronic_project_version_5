<!-- pattern-examples:start -->
# SparkFun Serial MP3 Player Shield - MY1690X-16S · example_0006

[board_pattern_audio_player](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef529a)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ef529a modules">](../../../oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/README.md#inside-the-board)

Source · sparkfun · ef529a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_serial_mp3_player_shield_my1690_x_spark_fun_serial_mp3_player_shield_my1690_x_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/bus_channel/README.md) | Q1 · BSS138 | [B1](../../../functional_block_level_translation_bus_channel/example/example_0019/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/cc_pulldown/README.md) | R2 · 5.1k | [B2](../../../functional_block_communication_usb_cc_pulldown/example/example_0026/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0009/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · Green | [B4](../../../functional_block_indicator_activity/example/example_0934/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · Red | [B5](../../../functional_block_indicator_status_power/example/example_0349/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 2.2uF · 2 × 47uF | [B6](../../../functional_block_analog_capacitor/example/example_1716/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1717/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1718/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1719/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × BAT60A | [B10](../../../functional_block_analog_diode/example/example_0591/README.md), [B11](../../../functional_block_analog_diode/example/example_0592/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R7 · 10k | [B12](../../../functional_block_analog_rail_bias/example/example_2031/README.md) |
| [Player](../../../../navigation/functional_block/audio/player/my1690x/README.md) | U2 · MY1690X | [B13](../../../functional_block_audio_player_my1690x/example/example_0002/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | BUSY · CD + 3 more | [B14](../../../functional_block_configuration_strap/example/example_1086/README.md), [B15](../../../functional_block_configuration_strap/example/example_1087/README.md), [B16](../../../functional_block_configuration_strap/example/example_1088/README.md), [B17](../../../functional_block_configuration_strap/example/example_1089/README.md), [B18](../../../functional_block_configuration_strap/example/example_1090/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | B1 · 32 pads · 2.54 mm | [B19](../../../functional_block_connector_arduino/example/example_0060/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | J1 · 3.5mm TRRS | [B20](../../../functional_block_connector_contact/example/example_0441/README.md) |
| [Stereo line contacts header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J2 · 4 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2898/README.md) |
| [Open ISP footprint header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | J5 · 2 × 3 · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2899/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J4 · USB_C_Receptacle | [B23](../../../functional_block_connector_usb/example/example_0376/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SMD_5.2x5.2mm_h2.5mm | [B24](../../../functional_block_input_switch/example/example_0713/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J6 · microSD | [B25](../../../functional_block_memory_removable/example/example_0106/README.md) |
| [3.3V_P rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF + 1 more | [B26](../../../functional_block_power_supply_bypass/example/example_1023/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1025/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1026/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L1 · 470Ohm | [B29](../../../functional_block_power_supply_ferrite/example/example_0160/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 6V/0.5A/1A | [B30](../../../functional_block_programming_reset/example/example_0215/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D5 · DT1042-04SO | [B31](../../../functional_block_protection_transient_suppression/example/example_0112/README.md) |
<!-- pattern-examples:end -->
