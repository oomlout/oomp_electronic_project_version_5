<!-- pattern-examples:start -->
# Adafruit Bluefruit LE UART Friend · example_0006

[board_pattern_radio_bluetooth](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27a5af)

[<img src="../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/oomp_normalized/presentation/module_square.svg" width="540" alt="27a5af modules">](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/README.md#inside-the-board)

Source · adafruit · 27a5af · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_uart_friend_pcb_adafruit_bluefruit_le_uart_friend_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D3 · MBR120 | [B1](../../../functional_block_power_supply_diode_or/example/example_0003/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | 2 × 1n4148 | [B2](../../../functional_block_level_translation_diode/example/example_0002/README.md), [B3](../../../functional_block_level_translation_diode/example/example_0003/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · RED | [B4](../../../functional_block_indicator_activity/example/example_0059/README.md), [B5](../../../functional_block_indicator_activity/example/example_0060/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Output bypass C2 · Output bypass C4 | [B6](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0004/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1n4148 | [B7](../../../functional_block_analog_diode/example/example_0067/README.md), [B8](../../../functional_block_analog_diode/example/example_0068/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 2K | [B9](../../../functional_block_analog_resistor/example/example_0102/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz (535-9166-2-ND) | [B10](../../../functional_block_clock_crystal/example/example_0017/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/mdbt40/README.md) | U1 · NRF51822_MODULE_MDBT40<br>Local bypass C1 (inferred) | [B11](../../../functional_block_communication_radio_mdbt40/example/example_0001/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0229/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B12](../../../functional_block_connector_contact/example/example_0012/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0208/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · EG1319 | [B14](../../../functional_block_input_switch/example/example_0087/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × FCTRST · SWCLK + 1 more | [B16](../../../functional_block_test_contact/example/example_0067/README.md), [B17](../../../functional_block_test_contact/example/example_0068/README.md), [B18](../../../functional_block_test_contact/example/example_0069/README.md), [B19](../../../functional_block_test_contact/example/example_0070/README.md) |
<!-- pattern-examples:end -->
