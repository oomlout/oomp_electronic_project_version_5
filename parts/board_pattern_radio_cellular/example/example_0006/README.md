<!-- pattern-examples:start -->
# Adafruit SIM808 Shield · example_0006

[board_pattern_radio_cellular](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10b229)

[<img src="../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="10b229 modules">](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/README.md#inside-the-board)

Source · adafruit · 10b229 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C1 (inferred) | [B1](../../../functional_block_battery_charger/example/example_0002/README.md), [B53](../../../functional_block_power_supply_bypass/example/example_0055/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · BLUE + 1 more | [B2](../../../functional_block_indicator_activity/example/example_0015/README.md), [B3](../../../functional_block_indicator_activity/example/example_0016/README.md), [B4](../../../functional_block_indicator_activity/example/example_0017/README.md), [B5](../../../functional_block_indicator_activity/example/example_0018/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10pF · 2 × 10uF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0026/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0029/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0030/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0031/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0027/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0028/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 6 × 1N4148 · MBR120 + 2 more | [B12](../../../functional_block_analog_diode/example/example_0034/README.md), [B13](../../../functional_block_analog_diode/example/example_0035/README.md), [B14](../../../functional_block_analog_diode/example/example_0036/README.md), [B15](../../../functional_block_analog_diode/example/example_0037/README.md), [B16](../../../functional_block_analog_diode/example/example_0038/README.md), [B17](../../../functional_block_analog_diode/example/example_0039/README.md), [B18](../../../functional_block_analog_diode/example/example_0040/README.md), [B19](../../../functional_block_analog_diode/example/example_0041/README.md), [B20](../../../functional_block_analog_diode/example/example_0042/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R6 · 10K | [B21](../../../functional_block_analog_rail_bias/example/example_0038/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · DTC143ZUAT106 | [B22](../../../functional_block_analog_transistor/example/example_0003/README.md) |
| [Cellular](../../../../navigation/functional_block/communication/cellular/README.md) | U3 · SIM808<br>Local bypass C5 (inferred) · Local bypass C7 (inferred) | [B23](../../../functional_block_communication_cellular/example/example_0001/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0054/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0053/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 5 × SOLDERJUMPER_CLOSED · SOLDERJUMPER + 1 more | [B24](../../../functional_block_configuration_strap/example/example_0018/README.md), [B25](../../../functional_block_configuration_strap/example/example_0019/README.md), [B26](../../../functional_block_configuration_strap/example/example_0020/README.md), [B27](../../../functional_block_configuration_strap/example/example_0021/README.md), [B28](../../../functional_block_configuration_strap/example/example_0022/README.md), [B29](../../../functional_block_configuration_strap/example/example_0023/README.md), [B30](../../../functional_block_configuration_strap/example/example_0024/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X4 · 4UCONN_18510 | [B31](../../../functional_block_connector_audio/example/example_0001/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | CN2 · 2 pads · 2 mm | [B32](../../../functional_block_connector_battery/example/example_0005/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | X1 · uFL | [B33](../../../functional_block_connector_coax/example/example_0001/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | X3 · uFL | [B34](../../../functional_block_connector_contact/example/example_0007/README.md) |
| [Buzzer header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_0088/README.md), [B37](../../../functional_block_connector_header/example/example_0090/README.md), [B38](../../../functional_block_connector_header/example/example_0091/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 10 pads · 2.54 mm · 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0089/README.md), [B41](../../../functional_block_connector_header/example/example_0094/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP7 · 6 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_0092/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP10 · 8 pads · 2.54 mm | [B40](../../../functional_block_connector_header/example/example_0093/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP6 · 8 pads · 2.54 mm | [B42](../../../functional_block_connector_header/example/example_0095/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 3 × 1 pads | [B43](../../../functional_block_connector_header/example/example_0096/README.md), [B44](../../../functional_block_connector_header/example/example_0097/README.md), [B45](../../../functional_block_connector_header/example/example_0098/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | M1 · 38 pads · 2.54 mm | [B46](../../../functional_block_connector_header_arduino/example/example_0001/README.md) |
| [Sim](../../../../navigation/functional_block/connector/sim/README.md) | X6 · SIM_LOCKAMPHENOL | [B47](../../../functional_block_connector_sim/example/example_0001/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EG1390 · EVQQ2 | [B48](../../../functional_block_input_switch/example/example_0041/README.md), [B49](../../../functional_block_input_switch/example/example_0042/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC1 · 74VHCT125PW | [B50](../../../functional_block_logic_buffer/example/example_0001/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 33pF | [B54](../../../functional_block_power_supply_bypass/example/example_0056/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 33pF | [B55](../../../functional_block_power_supply_bypass/example/example_0057/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L2 · 33nH | [B56](../../../functional_block_power_supply_inductor/example/example_0002/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TPTP11R | [B57](../../../functional_block_test_contact/example/example_0021/README.md) |
<!-- pattern-examples:end -->
