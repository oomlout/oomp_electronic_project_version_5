<!-- pattern-examples:start -->
# HX711 Load Cell easyC · example_0001

[board_pattern_sensor_load_cell](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b3ba5)

[<img src="../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0b3ba5 modules">](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md#inside-the-board)

Source · soldered_electronics · 0b3ba5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Converter](../../../../navigation/functional_block/analog/converter/hx711/README.md) | U1 · HX711<br>Local bypass C6 (inferred) | [B1](../../../functional_block_analog_converter_hx711/example/example_0002/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0886/README.md) |
| [RC filter](../../../../navigation/functional_block/analog/rc_filter/README.md) | R1 · 100R | [B2](../../../functional_block_analog_rc_filter/example/example_0001/README.md) |
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K3 · easyC-SMD | [B3](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 10k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/avr/attiny404/README.md) | U2 · ATTINY404-SSNR<br>Local bypass C7 | [B5](../../../functional_block_controller_microcontroller_avr_attiny404/example/example_0002/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/switch/README.md) | K6 · DSHP03TS-S | [B6](../../../functional_block_configuration_address_switch/example/example_0001/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 5 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_1296/README.md), [B8](../../../functional_block_connector_header/example/example_1297/README.md) |
| [3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 100nF | [B9](../../../functional_block_power_supply_bypass/example/example_0885/README.md) |
| [Updi](../../../../navigation/functional_block/programming/updi/README.md) | K4 · HEADER-UPDI | [B11](../../../functional_block_programming_updi/example/example_0003/README.md) |
<!-- pattern-examples:end -->
