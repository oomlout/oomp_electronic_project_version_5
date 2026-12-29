<!-- pattern-examples:start -->
# HDMI-Display_v11 · example_0004

[board_pattern_display_hdmi](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910)

[<img src="../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/presentation/module_square.svg" width="540" alt="dce910 modules">](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md#inside-the-board)

Source · watterott · dce910 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [HDMI input](../../../../navigation/functional_block/connector/hdmi/README.md) | HDMI0 · HDMI-A | [B1](../../../functional_block_connector_hdmi/example/example_0008/README.md) |
| [TFP401A receiver](../../../../navigation/functional_block/display/hdmi/README.md) | IC1 · TFP401A-PAD<br>Local bypass C1 · Local bypass C2 · Local bypass C3 · Local bypass C4 · Local bypass C5 · Local bypass C6 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| [Display identification](../../../../navigation/functional_block/memory/eeprom/README.md) | IC2 · 24LC02B | [B3](../../../functional_block_memory_eeprom/example/example_0031/README.md) |
| [Panel connectors](../../../../navigation/functional_block/display/tft/README.md) | LCD_TOP0 · ER-TFT050-3 | [B4](../../../functional_block_display_tft/example/example_0001/README.md) |
| [Backlight supply](../../../../navigation/functional_block/driver/led/README.md) | IC3 · IS31BL3506A-TTLS2 | [B5](../../../functional_block_driver_led/example/example_0001/README.md) |
| [ATmega32U4](../../../../navigation/functional_block/controller/microcontroller/README.md) | IC4 · ATMEGA32U4-MU<br>Local bypass C11 · Local bypass C13 · Local bypass C14 · Local bypass C15 | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| [USB data and power](../../../../navigation/functional_block/connector/usb/micro_b/README.md) | USB0 · USB-MICROB | [B7](../../../functional_block_connector_usb_micro_b/example/example_0006/README.md) |
| [Panel logic supply](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) | IC5 · LDO-TS1117CW-3V3 | [B8](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0002/README.md) |
| [Logic translation](../../../../navigation/functional_block/interface/level_translation/README.md) | T6 · BSS138PS | [B9](../../../functional_block_interface_level_translation/example/example_0004/README.md) |
| [External control](../../../../navigation/functional_block/connector/header/power_data/README.md) | RPI0 · 2 × 8 · 2.54 mm | [B10](../../../functional_block_connector_header_power_data/example/example_0055/README.md) |
| [Touch options](../../../../navigation/functional_block/interface/touch/README.md) | TP_BOT0 · FPC04 | [B11](../../../functional_block_interface_touch/example/example_0001/README.md) |
| [AVR programming](../../../../navigation/functional_block/programming/debug_port/README.md) | ISP0 · ISP | [B12](../../../functional_block_programming_debug_port/example/example_0064/README.md) |
| [Indicators and switch](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · green | [B13](../../../functional_block_indicator_status/example/example_0447/README.md) |
<!-- pattern-examples:end -->
