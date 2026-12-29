<!-- pattern-examples:start -->
# Metro THM+LDO · example_0014

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c)

[<img src="../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3a104c modules">](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/README.md#inside-the-board)

Source · adafruit · 3a104c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | ON0 · GREEN | [B1](../../../functional_block_indicator_status_power/example/example_0027/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × YELLOW · RED | [B2](../../../functional_block_indicator_activity/example/example_0078/README.md), [B3](../../../functional_block_indicator_activity/example/example_0079/README.md), [B4](../../../functional_block_indicator_activity/example/example_0080/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | ZU4 · ATMEGA328P-AU | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G<br>Input bypass C12 | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C13 · Output bypass C3 | [B7](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0007/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/README.md) | U5 · LMV358IDGKR | [B8](../../../functional_block_analog_amplifier/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 5 × 0.1uF · 2 × DNP + 1 more | [B9](../../../functional_block_analog_capacitor/example/example_0102/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0103/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0479/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0104/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0105/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0106/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0107/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0108/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 1N4148 · MBR120 | [B17](../../../functional_block_analog_diode/example/example_0080/README.md), [B18](../../../functional_block_analog_diode/example/example_0081/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K · 1K | [B19](../../../functional_block_analog_rail_bias/example/example_0177/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0178/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0179/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0180/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0181/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 2 × 22 + 1 more | [B24](../../../functional_block_analog_resistor/example/example_0116/README.md), [B25](../../../functional_block_analog_resistor/example/example_0117/README.md), [B26](../../../functional_block_analog_resistor/example/example_0118/README.md), [B27](../../../functional_block_analog_resistor/example/example_0119/README.md), [B28](../../../functional_block_analog_resistor/example/example_0120/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · CSTCE16M0V53-R0 16MHZ | [B29](../../../functional_block_clock_crystal/example/example_0021/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U4 · FT231XQ-x  | [B30](../../../functional_block_communication_usb_uart_ft231/example/example_0001/README.md) |
| [Ground link](../../../../navigation/functional_block/configuration/ground_link/README.md) | GROUND1 · SJ | [B31](../../../functional_block_configuration_ground_link/example/example_0002/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ · SOLDERJUMPER_2WAY | [B32](../../../functional_block_configuration_strap/example/example_0093/README.md), [B33](../../../functional_block_configuration_strap/example/example_0137/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | AD0 · 6 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_0324/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 10 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_0325/README.md), [B37](../../../functional_block_connector_header/example/example_0327/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_0326/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_0328/README.md) |
| [Switch control header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | JP1 · 1 pads | [B39](../../../functional_block_connector_header/example/example_0329/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | X1 · 2.1MMJACKSMT | [B40](../../../functional_block_connector_power_barrel/example/example_0002/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · 20329 | [B41](../../../functional_block_connector_usb/example/example_0035/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EG1390 · SWITCH_TACT_SMT | [B42](../../../functional_block_input_switch/example/example_0120/README.md), [B43](../../../functional_block_input_switch/example/example_0121/README.md) |
| [Bulk](../../../../navigation/functional_block/power_supply/bulk/README.md) | 47uF+/6.3V+ · 47uF/25V | [B44](../../../functional_block_power_supply_bulk/example/example_0005/README.md), [B45](../../../functional_block_power_supply_bulk/example/example_0006/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 0.1uF | [B46](../../../functional_block_power_supply_bypass/example/example_0503/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × FERRITE | [B47](../../../functional_block_power_supply_ferrite/example/example_0016/README.md), [B48](../../../functional_block_power_supply_ferrite/example/example_0094/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | 2 × DMG3415U | [B49](../../../functional_block_power_supply_input_switch/example/example_0003/README.md), [B50](../../../functional_block_power_supply_input_switch/example/example_0004/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F2 · 500mA | [B51](../../../functional_block_programming_reset/example/example_0079/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R8 · 10K | [B52](../../../functional_block_programming_reset_bias/example/example_0016/README.md) |
<!-- pattern-examples:end -->
