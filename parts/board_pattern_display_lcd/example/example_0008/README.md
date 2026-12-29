<!-- pattern-examples:start -->
# Adafruit USB Serial Char LCD · example_0008

[board_pattern_display_lcd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ae0438)

[<img src="../../../oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ae0438 modules">](../../../oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/README.md#inside-the-board)

Source · adafruit · ae0438 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_usb_serial_rgb_character_backpack_pcb_adafruit_usb_serial_char_lcd_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | X3 · 16MHz | [B1](../../../functional_block_clock_crystal_network/example/example_0007/README.md) |
| [Usb filter](../../../../navigation/functional_block/communication/usb_filter/README.md) | CN1 · miniB | [B2](../../../functional_block_communication_usb_filter/example/example_0011/README.md) |
| [Backlight](../../../../navigation/functional_block/drive/backlight/README.md) | 3 × MMBT222 | [B3](../../../functional_block_drive_backlight/example/example_0026/README.md), [B4](../../../functional_block_drive_backlight/example/example_0027/README.md), [B5](../../../functional_block_drive_backlight/example/example_0028/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED0 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0094/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/at90usb162/README.md) | IC2 · AT90USB162<br>Local bypass C4 | [B7](../../../functional_block_controller_microcontroller_at90usb162/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 18 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0882/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | U$1 · 10 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0883/README.md) |
| [Power and data · JST PH](../../../../navigation/functional_block/connector/power_and_data/jst/ph/2_mm/README.md) | CN3 · 3 pads · 2 mm | [B10](../../../functional_block_connector_uart/example/example_0005/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0618/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | ISP6 · PINHD-2X3THM | [B12](../../../functional_block_programming_debug_port/example/example_0011/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | F1 · 500mA | [B13](../../../functional_block_protection_fuse/example/example_0010/README.md) |
<!-- pattern-examples:end -->
