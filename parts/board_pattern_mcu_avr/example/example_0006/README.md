<!-- pattern-examples:start -->
# ATmega328P Arduino Nano · example_0006

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10a0b7)

[<img src="../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/oomp_normalized/presentation/module_square.svg" width="540" alt="10a0b7 modules">](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/README.md#inside-the-board)

Source · hanqaqa · 10a0b7 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 16 MHz | [B1](../../../functional_block_clock_crystal/example/example_0073/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · SW_Push | [B2](../../../functional_block_programming_reset/example/example_0102/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · LED | [B3](../../../functional_block_indicator_activity/example/example_0346/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · LED | [B4](../../../functional_block_indicator_status_power/example/example_0141/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U1 · ATmega328P-A<br>Local bypass C5 · Local bypass C7 (inferred) | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0008/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0876/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6206/README.md) | U2 · XC6206P502MR | [B6](../../../functional_block_power_supply_linear_regulator_xc6206/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C8 · 100n | [B7](../../../functional_block_analog_capacitor/example/example_0697/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · D_Schottky | [B8](../../../functional_block_analog_diode/example/example_0315/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k | [B9](../../../functional_block_analog_rail_bias/example/example_0751/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0752/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | U3 · CP2102N-Axx-xQFN28 | [B11](../../../functional_block_communication_usb_uart_cp2102/example/example_0003/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | A1 · 30 pads | [B12](../../../functional_block_connector_arduino/example/example_0028/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle_USB2.0 | [B13](../../../functional_block_connector_usb/example/example_0175/README.md) |
| [/Vbus_f rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 100n · 1u | [B14](../../../functional_block_power_supply_bypass/example/example_0873/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0877/README.md) |
| [+3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 100n | [B15](../../../functional_block_power_supply_bypass/example/example_0874/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 100n | [B16](../../../functional_block_power_supply_bypass/example/example_0875/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J2 · ICSP | [B19](../../../functional_block_programming_debug_port/example/example_0017/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · Polyfuse | [B20](../../../functional_block_protection_overcurrent/example/example_0010/README.md) |
<!-- pattern-examples:end -->
