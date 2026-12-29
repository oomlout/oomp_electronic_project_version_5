<!-- pattern-examples:start -->
# Adafruit FONA 800 GSM Breakout · example_0010

[board_pattern_radio_cellular](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0c58)

[<img src="../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ae0c58 modules">](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/README.md#inside-the-board)

Source · adafruit · ae0c58 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fona_800_gsm_breakout_pcb_adafruit_fona_800_gsm_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Cellular](../../../../navigation/functional_block/communication/cellular/sim800/README.md) | U1 · SIM800H/L<br>Local bypass C5 (inferred) | [B1](../../../functional_block_communication_cellular_sim800/example/example_0002/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0620/README.md) |
| [Low side transistor](../../../../navigation/functional_block/drive/low_side_transistor/README.md) | Q1 · DTC143ZUAT106 | [B2](../../../functional_block_drive_low_side_transistor/example/example_0004/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · BLUE + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0250/README.md), [B4](../../../functional_block_indicator_activity/example/example_0251/README.md), [B5](../../../functional_block_indicator_activity/example/example_0252/README.md), [B6](../../../functional_block_indicator_activity/example/example_0253/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 10pF · 4 × 33pF + 1 more | [B7](../../../functional_block_analog_capacitor/example/example_0397/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0405/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0406/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0398/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0399/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0400/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0401/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0402/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0403/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0404/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × 1N4148 · MMSZ5231BT1G | [B17](../../../functional_block_analog_diode/example/example_0226/README.md), [B18](../../../functional_block_analog_diode/example/example_0227/README.md), [B19](../../../functional_block_analog_diode/example/example_0228/README.md), [B20](../../../functional_block_analog_diode/example/example_0229/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 2K | [B21](../../../functional_block_analog_rail_bias/example/example_0495/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C1 (inferred) | [B22](../../../functional_block_battery_charger/example/example_0020/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0621/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | X1 · SMACONNECTOR_EDGE_UFL | [B23](../../../functional_block_connector_antenna/example/example_0009/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X4 · AUDIO_3.5MMJACK_4POL | [B24](../../../functional_block_connector_audio/example/example_0017/README.md) |
| [Buzzer output header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B25](../../../functional_block_connector_header/example/example_0884/README.md), [B26](../../../functional_block_connector_header/example/example_0885/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 12 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_0886/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B28](../../../functional_block_connector_header/example/example_0887/README.md), [B29](../../../functional_block_connector_header/example/example_0888/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | VBUS0 · 1 pads | [B30](../../../functional_block_connector_header/example/example_0889/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN2 · 2 pads · 2 mm | [B31](../../../functional_block_connector_jst/example/example_0054/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · MicroB | [B32](../../../functional_block_connector_usb/example/example_0126/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B33](../../../functional_block_input_switch/example/example_0287/README.md) |
| [74vhct125](../../../../navigation/functional_block/level_translation/integrated/74vhct125/README.md) | IC1 · 74VHCT125PW | [B34](../../../functional_block_level_translation_integrated_74vhct125/example/example_0002/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 100uF · 33pF | [B35](../../../functional_block_power_supply_bypass/example/example_0619/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0622/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPTP11R | [B39](../../../functional_block_test_contact/example/example_0293/README.md) |
<!-- pattern-examples:end -->
