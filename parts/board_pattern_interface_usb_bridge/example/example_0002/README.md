<!-- pattern-examples:start -->
# Adafruit FT232 H Original · example_0002

[board_pattern_interface_usb_bridge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3fe99a)

[<img src="../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3fe99a modules">](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/README.md#inside-the-board)

Source · adafruit · 3fe99a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Serial eeprom](../../../../navigation/functional_block/memory/serial_eeprom/README.md) | IC1 · 93LC56B | [B1](../../../functional_block_memory_serial_eeprom/example/example_0001/README.md) |
| [Filter](../../../../navigation/functional_block/power_supply/filter/README.md) | 2 × Ferrite | [B2](../../../functional_block_power_supply_filter/example/example_0001/README.md), [B3](../../../functional_block_power_supply_filter/example/example_0002/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | green · red | [B4](../../../functional_block_indicator_activity/example/example_0092/README.md), [B5](../../../functional_block_indicator_activity/example/example_0093/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 12K · 12K 1% + 1 more | [B6](../../../functional_block_analog_rail_bias/example/example_0206/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0207/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0208/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Q1 · CSTCR 12MHz | [B9](../../../functional_block_clock_resonator/example/example_0003/README.md) |
| [Usb bridge](../../../../navigation/functional_block/communication/usb_bridge/ft232h/README.md) | IC2 · FT232HQ<br>Local bypass C2 (inferred) · Local bypass C6 (inferred) | [B10](../../../functional_block_communication_usb_bridge_ft232h/example/example_0001/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0306/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0307/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | U$2 · 10 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0366/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | U$3 · 10 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0367/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · MiniB | [B13](../../../functional_block_connector_usb/example/example_0047/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B16](../../../functional_block_power_supply_bypass/example/example_0307/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 0.1uF | [B17](../../../functional_block_power_supply_bypass/example/example_0308/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B18](../../../functional_block_power_supply_bypass/example/example_0769/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 12K | [B20](../../../functional_block_programming_reset_bias/example/example_0019/README.md) |
<!-- pattern-examples:end -->
