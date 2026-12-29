<!-- pattern-examples:start -->
# Adafruit FT232 H · example_0004

[board_pattern_interface_usb_bridge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b60507)

[<img src="../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b60507 modules">](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/README.md#inside-the-board)

Source · adafruit · b60507 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Serial eeprom](../../../../navigation/functional_block/memory/serial_eeprom/README.md) | IC1 · 93LC56B<br>Local bypass C5 (inferred) | [B1](../../../functional_block_memory_serial_eeprom/example/example_0002/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [Filter](../../../../navigation/functional_block/power_supply/filter/README.md) | 2 × Ferrite | [B2](../../../functional_block_power_supply_filter/example/example_0004/README.md), [B3](../../../functional_block_power_supply_filter/example/example_0005/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0147/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | green · red | [B5](../../../functional_block_indicator_activity/example/example_0264/README.md), [B6](../../../functional_block_indicator_activity/example/example_0265/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 12K | [B7](../../../functional_block_communication_i2c_pullups/example/example_0064/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C10 · Output bypass C9 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0035/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 5.1K · 12K + 1 more | [B9](../../../functional_block_analog_rail_bias/example/example_0542/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0543/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0544/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Q1 · 12MHz | [B14](../../../functional_block_clock_resonator/example/example_0013/README.md) |
| [Usb bridge](../../../../navigation/functional_block/communication/usb_bridge/ft232h/README.md) | IC2 · FT232HQ<br>Local bypass C7 (inferred) | [B15](../../../functional_block_communication_usb_bridge_ft232h/example/example_0002/README.md), [B21](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 11 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0938/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USBC | [B17](../../../functional_block_connector_usb/example/example_0131/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SWITCH_DPDTEG1390 | [B18](../../../functional_block_input_switch/example/example_0308/README.md) |
| [VCCA rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B19](../../../functional_block_power_supply_bypass/example/example_0666/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 0.1uF | [B20](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 0.1uF | [B22](../../../functional_block_power_supply_bypass/example/example_0677/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B23](../../../functional_block_power_supply_bypass/example/example_0769/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 12K | [B25](../../../functional_block_programming_reset_bias/example/example_0059/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPTP17R | [B26](../../../functional_block_test_contact/example/example_0310/README.md), [B27](../../../functional_block_test_contact/example/example_0311/README.md) |
<!-- pattern-examples:end -->
