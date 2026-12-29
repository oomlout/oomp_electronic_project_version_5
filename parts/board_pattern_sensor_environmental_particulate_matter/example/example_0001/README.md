<!-- pattern-examples:start -->
# PMS7003 Adapter · example_0001

[board_pattern_sensor_environmental_particulate_matter](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e25e9)

[<img src="../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2e25e9 modules">](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/README.md#inside-the-board)

Source · soldered_electronics · 2e25e9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_pms7003_sensor_adapter_hardware_design_sensor_pms7003_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · adapter · uart

UART adapter for an external PMS7003. The board provides power conversion and connector access. The particulate sensor is external.

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/tps613222/README.md) | U1 · TPS613222A<br>Output bypass C1 · Output bypass C2 | [B1](../../../functional_block_power_supply_switching_converter_tps613222/example/example_0001/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/1_27_mm/dual_row/README.md) | K2 · 2 × 5 · 1.27 mm | [B2](../../../functional_block_connector_header/example/example_1301/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | K1 · 6 pads · 2.54 mm | [B3](../../../functional_block_connector_header/example/example_1302/README.md) |
<!-- pattern-examples:end -->
