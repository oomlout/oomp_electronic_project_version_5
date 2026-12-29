<!-- pattern-examples:start -->
# Adafruit LSM303 DLHC · example_0005

[board_pattern_sensor_magnetic_compass](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm303_pcb_adafruit_lsm303_dlhc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a36d49)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm303_pcb_adafruit_lsm303_dlhc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a36d49 modules">](../../../oomp_project_github_adafruit_adafruit_lsm303_pcb_adafruit_lsm303_dlhc_current/README.md#inside-the-board)

Source · adafruit · a36d49 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm303_pcb_adafruit_lsm303_dlhc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm303dlhc/README.md) | U1 · LSM303DLHC<br>Local bypass C2 | [B1](../../../functional_block_sensor_motion_lsm303dlhc/example/example_0002/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0041/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0042/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) | U2 · RT9193<br>Input bypass C5 | [B4](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0004/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_0793/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10µF | [B6](../../../functional_block_power_supply_bypass/example/example_0576/README.md) |
<!-- pattern-examples:end -->
