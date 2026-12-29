<!-- pattern-examples:start -->
# L86-M33 GNSS easyC · example_0026

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a40f06)

[<img src="../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a40f06 modules">](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md#inside-the-board)

Source · soldered_electronics · a40f06 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | K3 · CR1220_HOLDER | [B1](../../../functional_block_battery_backup/example/example_0003/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | Q1 · NPN | [B2](../../../functional_block_programming_reset/example/example_0103/README.md) |
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K5 · easyC-SMD | [B3](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · blue | [B4](../../../functional_block_indicator_activity/example/example_0352/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · purple | [B5](../../../functional_block_indicator_status_power/example/example_0148/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 10k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0092/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny1604/README.md) | U5 · ATTINY1604-SSNR<br>Local bypass C3 (inferred) · Local bypass C5 | [B7](../../../functional_block_controller_microcontroller_attiny1604/example/example_0001/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0888/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1k | [B8](../../../functional_block_analog_resistor/example/example_0416/README.md), [B9](../../../functional_block_analog_resistor/example/example_0417/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/l86/README.md) | U2 · L86-M33<br>Local bypass C2 (inferred) | [B10](../../../functional_block_communication_gnss_l86/example/example_0001/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0887/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/switch/README.md) | K8 · DSHP03TS-S | [B11](../../../functional_block_configuration_address_switch/example/example_0001/README.md) |
| [Pulldown](../../../../navigation/functional_block/configuration/pulldown/README.md) | R5 · 10k | [B12](../../../functional_block_configuration_pulldown/example/example_0013/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | K1 · IPX connector with SMA | [B13](../../../functional_block_connector_antenna/example/example_0013/README.md) |
| [Updi](../../../../navigation/functional_block/programming/updi/README.md) | K6 · HEADER-UPDI | [B16](../../../functional_block_programming_updi/example/example_0003/README.md) |
<!-- pattern-examples:end -->
