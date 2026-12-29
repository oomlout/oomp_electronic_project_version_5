<!-- pattern-examples:start -->
# Adafruit USB Host BFF · example_0003

[board_pattern_interface_usb_host](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6eef)

[<img src="../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bb6eef modules">](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/README.md#inside-the-board)

Source · adafruit · bb6eef · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_usb_host_bff_pcb_adafruit_usb_host_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · spi · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | Y1 · 12MHz/12pF | [B1](../../../functional_block_clock_crystal_network/example/example_0008/README.md) |
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q1 · DMG3415UFY | [B2](../../../functional_block_power_supply_load_switch/example/example_0012/README.md) |
| [USB](../../../../navigation/functional_block/protection/usb/README.md) | Z3 · PGB1010402 | [B3](../../../functional_block_protection_usb/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | PWR0 · Green | [B4](../../../functional_block_indicator_activity/example/example_0271/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF | [B5](../../../functional_block_analog_capacitor/example/example_0435/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0436/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0551/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 ohm | [B8](../../../functional_block_analog_resistor/example/example_0284/README.md), [B9](../../../functional_block_analog_resistor/example/example_0285/README.md) |
| [Usb host](../../../../navigation/functional_block/communication/usb_host/max3421e/README.md) | U1 · MAX3421E<br>Local bypass C3 (inferred) | [B10](../../../functional_block_communication_usb_host_max3421e/example/example_0001/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0674/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 3 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0963/README.md) |
| [Header](../../../../navigation/functional_block/connector/header/README.md) | 2 × HEADER-1X7_CASTEL | [B12](../../../functional_block_connector_header/example/example_0964/README.md), [B13](../../../functional_block_connector_header/example/example_1084/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · MicroUSB | [B14](../../../functional_block_connector_usb/example/example_0134/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C18 · 0.1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0674/README.md) |
| [5.0V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 22uF | [B17](../../../functional_block_power_supply_bypass/example/example_0675/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0675/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 22uF | [B18](../../../functional_block_power_supply_bypass/example/example_0676/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · Ferrite | [B20](../../../functional_block_power_supply_ferrite/example/example_0088/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 10K | [B21](../../../functional_block_programming_reset_bias/example/example_0061/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | PTC1 · 500mA | [B22](../../../functional_block_protection_fuse/example/example_0012/README.md) |
<!-- pattern-examples:end -->
