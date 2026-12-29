<!-- pattern-examples:start -->
# Adafruit FONA 800 Shield · example_0009

[board_pattern_radio_cellular](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8b1af)

[<img src="../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a8b1af modules">](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/README.md#inside-the-board)

Source · adafruit · a8b1af · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C1 (inferred) · Local bypass C7 (inferred) | [B1](../../../functional_block_battery_charger/example/example_0019/README.md), [B53](../../../functional_block_power_supply_bypass/example/example_0613/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0611/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · BLUE + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0238/README.md), [B3](../../../functional_block_indicator_activity/example/example_0239/README.md), [B4](../../../functional_block_indicator_activity/example/example_0240/README.md), [B5](../../../functional_block_indicator_activity/example/example_0241/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 10pF · 4 × 33pF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0378/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0385/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0386/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0387/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0379/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0380/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0381/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0382/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0383/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0384/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 5 × 1N4148 · MBRA120 + 2 more | [B16](../../../functional_block_analog_diode/example/example_0214/README.md), [B17](../../../functional_block_analog_diode/example/example_0215/README.md), [B18](../../../functional_block_analog_diode/example/example_0216/README.md), [B19](../../../functional_block_analog_diode/example/example_0217/README.md), [B20](../../../functional_block_analog_diode/example/example_0218/README.md), [B21](../../../functional_block_analog_diode/example/example_0219/README.md), [B22](../../../functional_block_analog_diode/example/example_0220/README.md), [B23](../../../functional_block_analog_diode/example/example_0221/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R6 · 4.7K | [B24](../../../functional_block_analog_rail_bias/example/example_0482/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · DTC143ZUAT106 | [B25](../../../functional_block_analog_transistor/example/example_0057/README.md) |
| [Cellular](../../../../navigation/functional_block/communication/cellular/README.md) | U1 · SIM800H/L | [B26](../../../functional_block_communication_cellular/example/example_0002/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 5 × SOLDERJUMPER_CLOSED · SOLDERJUMPER_2WAY | [B27](../../../functional_block_configuration_strap/example/example_0266/README.md), [B28](../../../functional_block_configuration_strap/example/example_0267/README.md), [B29](../../../functional_block_configuration_strap/example/example_0268/README.md), [B30](../../../functional_block_configuration_strap/example/example_0269/README.md), [B31](../../../functional_block_configuration_strap/example/example_0270/README.md), [B32](../../../functional_block_configuration_strap/example/example_0271/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X4 · 4UCONN_18510 | [B33](../../../functional_block_connector_audio/example/example_0016/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN2 · 2 pads · 2 mm | [B34](../../../functional_block_connector_battery/example/example_0026/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | X1 · uFL | [B35](../../../functional_block_connector_coax/example/example_0003/README.md) |
| [Buzzer header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0835/README.md), [B38](../../../functional_block_connector_header/example/example_0837/README.md), [B44](../../../functional_block_connector_header/example/example_0843/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_0836/README.md), [B42](../../../functional_block_connector_header/example/example_0841/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP9 · 2 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_0838/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP7 · 6 pads · 2.54 mm | [B40](../../../functional_block_connector_header/example/example_0839/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP10 · 8 pads · 2.54 mm | [B41](../../../functional_block_connector_header/example/example_0840/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP6 · 8 pads · 2.54 mm | [B43](../../../functional_block_connector_header/example/example_0842/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | PWM0 · 1 pads | [B45](../../../functional_block_connector_header/example/example_0844/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | M1 · 38 pads · 2.54 mm | [B46](../../../functional_block_connector_header_arduino/example/example_0005/README.md) |
| [Sim](../../../../navigation/functional_block/connector/sim/README.md) | X6 · SIM_LOCKAMPHENOL | [B47](../../../functional_block_connector_sim/example/example_0004/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EG1390 · KMR2 | [B48](../../../functional_block_input_switch/example/example_0281/README.md), [B49](../../../functional_block_input_switch/example/example_0282/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74VHCT125PW | [B50](../../../functional_block_logic_buffer/example/example_0019/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 10pF · 33pF | [B52](../../../functional_block_power_supply_bypass/example/example_0612/README.md), [B54](../../../functional_block_power_supply_bypass/example/example_0614/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPTP11R | [B55](../../../functional_block_test_contact/example/example_0280/README.md) |
<!-- pattern-examples:end -->
