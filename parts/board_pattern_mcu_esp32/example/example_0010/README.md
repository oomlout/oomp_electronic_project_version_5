<!-- pattern-examples:start -->
# Adafruit Itsy Bitsy ESP32 · example_0010

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc)

[<img src="../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/presentation/module_square.svg" width="540" alt="35afdc modules">](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/README.md#inside-the-board)

Source · adafruit · 35afdc · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D1 · BAT20J | [B1](../../../functional_block_power_supply_diode_or/example/example_0005/README.md) |
| [Voltage sense](../../../../navigation/functional_block/power_supply/voltage_sense/README.md) | R5 · 20K | [B2](../../../functional_block_power_supply_voltage_sense/example/example_0002/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | Q5 · DUAL NPN | [B3](../../../functional_block_programming_boot/example/example_0004/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0048/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · RED | [B5](../../../functional_block_indicator_activity/example/example_0074/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X3 · ESP32-PICO-MINI-02MINI | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Input bypass C7 · Output bypass C1 · Output bypass C3 · Output bypass C5 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 47K | [B8](../../../functional_block_analog_rail_bias/example/example_0168/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0169/README.md) |
| [Buffer](../../../../navigation/functional_block/communication/buffer/README.md) | IC1 · 74AHCT1G125DCKR | [B10](../../../functional_block_communication_buffer/example/example_0003/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/README.md) | IC4 · CH9102F<br>Local bypass C22 (inferred) | [B11](../../../functional_block_communication_usb_uart/example/example_0001/README.md), [B18](../../../functional_block_power_supply_bypass/example/example_0271/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B12](../../../functional_block_connector_battery/example/example_0010/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP4 · 14 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0310/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X4 · 20329 | [B14](../../../functional_block_connector_usb/example/example_0033/README.md) |
| [Addressable LED](../../../../navigation/functional_block/indicator/addressable_led/README.md) | LED2 · WS2812B_SK6805_1515 | [B15](../../../functional_block_indicator_addressable_led/example/example_0012/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW2 · KMR2 | [B16](../../../functional_block_input_switch/example/example_0110/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C15 · 0.1uF | [B17](../../../functional_block_power_supply_bypass/example/example_0270/README.md) |
| [3.45V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 1uF | [B19](../../../functional_block_power_supply_bypass/example/example_0272/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 1uF | [B20](../../../functional_block_power_supply_bypass/example/example_0273/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R1 · 10K | [B21](../../../functional_block_power_supply_enable/example/example_0004/README.md) |
<!-- pattern-examples:end -->
