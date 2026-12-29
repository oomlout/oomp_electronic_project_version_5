<!-- pattern-examples:start -->
# ATmega328P Arduino Uno · example_0049

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c82784)

[<img src="../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c82784 modules">](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md#inside-the-board)

Source · hanqaqa · c82784 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle_USB2.0 | [B1](../../../functional_block_connector_usb/example/example_0180/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 16MHz | [B2](../../../functional_block_clock_crystal/example/example_0075/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · LED | [B3](../../../functional_block_indicator_activity/example/example_0350/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D5 · LED | [B4](../../../functional_block_indicator_status_power/example/example_0145/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328p/README.md) | U2 · ATmega328P-A<br>Local bypass C3 | [B5](../../../functional_block_controller_microcontroller_atmega328p/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ams1117/README.md) | U4 · AMS1117-3.3V | [B6](../../../functional_block_power_supply_linear_regulator_ams1117/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ams1117/README.md) | U3 · AMS1117-5V | [B7](../../../functional_block_power_supply_linear_regulator_ams1117/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 100n | [B8](../../../functional_block_analog_capacitor/example/example_0702/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0704/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0703/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0697/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × D_Schottky | [B12](../../../functional_block_analog_diode/example/example_0320/README.md), [B13](../../../functional_block_analog_diode/example/example_0315/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 5.1k | [B14](../../../functional_block_analog_rail_bias/example/example_0760/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 330 · 5.1k | [B15](../../../functional_block_analog_resistor/example/example_0414/README.md), [B16](../../../functional_block_analog_resistor/example/example_0415/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U1 · CH340C | [B17](../../../functional_block_communication_usb_uart_ch340/example/example_0004/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J2 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1291/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | A1 · 32 pads · 2.54 mm | [B19](../../../functional_block_connector_header_arduino/example/example_0008/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J3 · 2 × 3 · 2.54 mm | [B20](../../../functional_block_connector_header_isp/example/example_0003/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SW_Push | [B21](../../../functional_block_input_switch/example/example_0438/README.md) |
| [/Vbus_f rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 100n | [B22](../../../functional_block_power_supply_bypass/example/example_0873/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 100n | [B23](../../../functional_block_power_supply_bypass/example/example_0876/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 22u | [B24](../../../functional_block_power_supply_bypass/example/example_0884/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 10uH | [B25](../../../functional_block_power_supply_inductor/example/example_0030/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · Polyfuse | [B26](../../../functional_block_protection_overcurrent/example/example_0010/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D1 · PRTR5V0U2X | [B27](../../../functional_block_protection_transient_suppression/example/example_0011/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TestPoint | [B28](../../../functional_block_test_contact/example/example_0448/README.md), [B29](../../../functional_block_test_contact/example/example_0449/README.md) |
<!-- pattern-examples:end -->
