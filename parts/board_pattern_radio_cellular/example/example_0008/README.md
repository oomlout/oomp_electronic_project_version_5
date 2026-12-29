<!-- pattern-examples:start -->
# Adafruit FONA SIM5320 3 G Breakout · example_0008

[board_pattern_radio_cellular](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6963e5)

[<img src="../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6963e5 modules">](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/README.md#inside-the-board)

Source · adafruit · 6963e5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Cellular](../../../../navigation/functional_block/communication/cellular/sim5320/README.md) | U1 · SIM5320 | [B1](../../../functional_block_communication_cellular_sim5320/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · ORANGE + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0146/README.md), [B3](../../../functional_block_indicator_activity/example/example_0147/README.md), [B4](../../../functional_block_indicator_activity/example/example_0148/README.md), [B5](../../../functional_block_indicator_activity/example/example_0149/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 33pF · 3 × 10pF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0191/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0197/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0198/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0199/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0192/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0193/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0194/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0195/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0196/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 4 × 1N4148 · MMSZ5231BT1G | [B15](../../../functional_block_analog_diode/example/example_0116/README.md), [B16](../../../functional_block_analog_diode/example/example_0117/README.md), [B17](../../../functional_block_analog_diode/example/example_0118/README.md), [B18](../../../functional_block_analog_diode/example/example_0119/README.md), [B19](../../../functional_block_analog_diode/example/example_0120/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 2K | [B20](../../../functional_block_analog_rail_bias/example/example_0288/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0289/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R8 · 10K | [B22](../../../functional_block_analog_resistor/example/example_0167/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q2 · bss138 | [B23](../../../functional_block_analog_transistor/example/example_0028/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C1 (inferred) | [B24](../../../functional_block_battery_charger/example/example_0012/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0431/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | GPSBIAS0 · SOLDERJUMPER | [B25](../../../functional_block_configuration_strap/example/example_0157/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | 2 × uFL | [B26](../../../functional_block_connector_antenna/example/example_0004/README.md), [B27](../../../functional_block_connector_antenna/example/example_0005/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X4 · 4UCONN_18510 | [B28](../../../functional_block_connector_audio/example/example_0008/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 18 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_0530/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_0531/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN2 · 2 pads · 2 mm | [B31](../../../functional_block_connector_jst/example/example_0025/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · MicroB | [B32](../../../functional_block_connector_usb/example/example_0075/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B33](../../../functional_block_input_switch/example/example_0164/README.md) |
| [74vhct125](../../../../navigation/functional_block/level_translation/integrated/74vhct125/README.md) | IC1 · 74VHCT125PW | [B34](../../../functional_block_level_translation_integrated_74vhct125/example/example_0001/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 100uF · 2 × 33pF + 1 more | [B35](../../../functional_block_power_supply_bypass/example/example_0429/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0429/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_0430/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0432/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0432/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L2 · 33nH | [B41](../../../functional_block_power_supply_inductor/example/example_0013/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPTP11R | [B42](../../../functional_block_test_contact/example/example_0175/README.md) |
<!-- pattern-examples:end -->
