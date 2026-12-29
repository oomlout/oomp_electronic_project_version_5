<!-- pattern-examples:start -->
# MQ138 Breakout easyC · example_0002

[board_pattern_sensor_gas_volatile_organic_compounds](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cec37)

[<img src="../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4cec37 modules">](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/README.md#inside-the-board)

Source · soldered_electronics · 4cec37 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K1 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U2 · NMOS-DUAL | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0056/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/avr/attiny404/README.md) | U4 · ATTINY404-SSNR<br>Local bypass C4 | [B3](../../../functional_block_controller_microcontroller_avr_attiny404/example/example_0005/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps613222a/README.md) | U3 · TPS613222A<br>Output bypass C1 · Output bypass C2 | [B4](../../../functional_block_power_supply_switching_converter_boost_tps613222a/example/example_0002/README.md) |
| [Gas sensor](../../../../navigation/functional_block/sensor/gas/mq_series/README.md) | U1 · MQ-X | [B5](../../../functional_block_sensor_gas_mq_series/example/example_0002/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/switch/README.md) | K4 · DSHP03TS-S | [B6](../../../functional_block_configuration_address_switch/example/example_0001/README.md) |
| [Updi](../../../../navigation/functional_block/programming/updi/README.md) | K2 · HEADER-UPDI | [B7](../../../functional_block_programming_updi/example/example_0002/README.md) |
| [D0 light](../../../../navigation/functional_block/indicator/status/output/README.md) | D1 · purple | [B8](../../../functional_block_indicator_status_output/example/example_0002/README.md) |
<!-- pattern-examples:end -->
