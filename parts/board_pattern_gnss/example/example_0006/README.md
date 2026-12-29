<!-- pattern-examples:start -->
# Adafruit PA1010 D Mini GPS · example_0006

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=252cb3)

[<img src="../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/oomp_normalized/presentation/module_square.svg" width="540" alt="252cb3 modules">](../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/README.md#inside-the-board)

Source · adafruit · 252cb3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pa1010_d_mini_gps_pcb_adafruit_pa1010_d_mini_gps_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B1](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0009/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0036/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0050/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0009/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B5](../../../functional_block_analog_diode/example/example_0062/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · BATTERYCR1220_2 | [B6](../../../functional_block_battery_coin_cell/example/example_0003/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/pa1010d/README.md) | X1 · GPS_PA1010D | [B7](../../../functional_block_communication_gnss_pa1010d/example/example_0001/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0191/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | GREEN · RED | [B9](../../../functional_block_indicator_status/example/example_0122/README.md), [B10](../../../functional_block_indicator_status/example/example_0123/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · FERRITE | [B13](../../../functional_block_power_supply_ferrite/example/example_0010/README.md) |
<!-- pattern-examples:end -->
