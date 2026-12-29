<!-- pattern-examples:start -->
# Adafruit LIS2 MDL · example_0009

[board_pattern_sensor_magnetic_field](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cce162)

[<img src="../../../oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/oomp_normalized/presentation/module_square.svg" width="540" alt="cce162 modules">](../../../oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/README.md#inside-the-board)

Source · adafruit · cce162 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lis2_mdl_pcb_adafruit_lis2_mdl_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0171/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis2mdl/README.md) | IC1 · LIS2MDL<br>Local bypass C1 (inferred) · Local bypass C5 | [B6](../../../functional_block_sensor_motion_lis2mdl/example/example_0001/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B7](../../../functional_block_analog_capacitor/example/example_0472/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B8](../../../functional_block_analog_diode/example/example_0207/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B9](../../../functional_block_analog_rail_bias/example/example_0461/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0460/README.md) |
<!-- pattern-examples:end -->
