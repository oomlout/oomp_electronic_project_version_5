<!-- pattern-examples:start -->
# Adafruit BNO08x · example_0003

[board_pattern_sensor_motion_orientation](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=768ce9)

[<img src="../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/oomp_normalized/presentation/module_square.svg" width="540" alt="768ce9 modules">](../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/README.md#inside-the-board)

Source · adafruit · 768ce9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bno08x_pcb_adafruit_bno08x_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0092/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 3 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0136/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0137/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0138/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0025/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/bno080/README.md) | U1 · BNO080<br>Local bypass C1 (inferred) | [B7](../../../functional_block_sensor_motion_bno080/example/example_0001/README.md), [B17](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF · 0.1uF | [B8](../../../functional_block_analog_capacitor/example/example_0238/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0240/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0239/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X1 · 32.768 | [B11](../../../functional_block_clock_crystal/example/example_0032/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | PS0 · PS1 | [B12](../../../functional_block_configuration_strap/example/example_0162/README.md), [B13](../../../functional_block_configuration_strap/example/example_0163/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0581/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B15](../../../functional_block_indicator_status/example/example_0153/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74AHC4050 | [B16](../../../functional_block_level_translation_integrated_74hc4050/example/example_0019/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B18](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
<!-- pattern-examples:end -->
