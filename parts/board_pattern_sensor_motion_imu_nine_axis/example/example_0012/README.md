<!-- pattern-examples:start -->
# Adafruit ISM330 DHCX + LIS3 MDL Feather Wing · example_0012

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7bcdbe)

[<img src="../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7bcdbe modules">](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/README.md#inside-the-board)

Source · adafruit · 7bcdbe · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ism330_dhcx_lis3_mdl_feather_wing_pcb_adafruit_ism330_dhcx_lis3_mdl_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SOLDERJUMPER | [B1](../../../functional_block_configuration_address/example/example_0051/README.md), [B2](../../../functional_block_configuration_address/example/example_0052/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0094/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B4](../../../functional_block_communication_i2c_pullups/example/example_0041/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3mdl/README.md) | IC1 · LIS3MDL<br>Local bypass C5 | [B5](../../../functional_block_sensor_motion_lis3mdl/example/example_0004/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6dsox/README.md) | U$35 · LSM6DSOX | [B6](../../../functional_block_sensor_motion_lsm6dsox/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B7](../../../functional_block_analog_capacitor/example/example_0251/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0341/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0342/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/README.md) | MS1 · 30 pads | [B10](../../../functional_block_connector_feather/example/example_0011/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP3 · 16 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0614/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 3 × 4 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0615/README.md), [B13](../../../functional_block_connector_header/example/example_0616/README.md), [B14](../../../functional_block_connector_header/example/example_0617/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B15](../../../functional_block_input_switch/example/example_0189/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10uF | [B16](../../../functional_block_power_supply_bypass/example/example_0480/README.md) |
<!-- pattern-examples:end -->
