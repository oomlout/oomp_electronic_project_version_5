<!-- pattern-examples:start -->
# RPi-Display_Bplus_v10 · example_0044

[board_pattern_display_tft](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c2138)

[<img src="../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1c2138 modules">](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/README.md#inside-the-board)

Source · watterott · 1c2138 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pi host and expansion](../../../../navigation/functional_block/connector/raspberry_pi/README.md) | RPI0 · RPI | [B1](../../../functional_block_connector_raspberry_pi/example/example_0010/README.md) |
| [MI0283QT panel](../../../../navigation/functional_block/display/tft/README.md) | LCD0 · MI0283QT-11 | [B2](../../../functional_block_display_tft/example/example_0004/README.md) |
| [ADS7846 touch](../../../../navigation/functional_block/interface/touch/README.md) | IC1 · ADS7846<br>Local bypass C8 | [B3](../../../functional_block_interface_touch/example/example_0004/README.md) |
| [HAT identification](../../../../navigation/functional_block/memory/eeprom/README.md) | IC2 · 24LC32A | [B4](../../../functional_block_memory_eeprom/example/example_0033/README.md) |
| [PWM backlight](../../../../navigation/functional_block/driver/led/README.md) | R1 · 47 | [B5](../../../functional_block_driver_led/example/example_0005/README.md) |
| [TS5204 supply](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) | U1 · TS5204-3V3 | [B6](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0006/README.md) |
| [Service pads](../../../../navigation/functional_block/connector/header/power_data/README.md) | UNK5V-3V3 · 3 pads | [B7](../../../functional_block_connector_header_power_data/example/example_0061/README.md) |
| [Three buttons](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SWITCH-PTS840P | [B8](../../../functional_block_input_switch/example/example_0766/README.md) |
<!-- pattern-examples:end -->
