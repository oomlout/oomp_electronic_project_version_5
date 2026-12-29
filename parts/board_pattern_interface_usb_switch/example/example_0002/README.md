<!-- pattern-examples:start -->
# Adafruit TS3 USB30 USB 1 to 2 Switch · example_0002

[board_pattern_interface_usb_switch](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382)

[<img src="../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7c4382 modules">](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/README.md#inside-the-board)

Source · adafruit · 7c4382 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B1](../../../functional_block_indicator_status_power/example/example_0059/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C3 · Input bypass C4 · Input bypass C7 · Output bypass C1 (inferred) | [B2](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0015/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 47K · 2 × 5.1K | [B3](../../../functional_block_analog_rail_bias/example/example_0343/README.md), [B4](../../../functional_block_analog_rail_bias/example/example_0344/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0345/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0346/README.md) |
| [Usb switch](../../../../navigation/functional_block/communication/usb_switch/ts3usb30/README.md) | U1 · TS3USB30RSWR | [B7](../../../functional_block_communication_usb_switch_ts3usb30/example/example_0001/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B8](../../../functional_block_connector_header/example/example_0619/README.md), [B9](../../../functional_block_connector_header/example/example_0620/README.md) |
| [USB header](../../../../navigation/functional_block/connector/usb/header/2_54_mm/README.md) | 3 × 4 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0607/README.md), [B11](../../../functional_block_connector_header/example/example_0608/README.md), [B12](../../../functional_block_connector_header/example/example_0609/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · USB C | [B13](../../../functional_block_connector_usb/example/example_0086/README.md) |
<!-- pattern-examples:end -->
