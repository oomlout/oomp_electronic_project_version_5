<!-- pattern-examples:start -->
# Adafruit LSM9 DS0 PCB · example_0018

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd401d)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bd401d modules">](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/README.md#inside-the-board)

Source · adafruit · bd401d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm9_ds0_pcb_adafruit_lsm9_ds0_pcb_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0049/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0050/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C1 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0025/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds0tr/README.md) | U1 · LSM9DS0TR | [B4](../../../functional_block_sensor_motion_lsm9ds0tr/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.22uF · 10uF | [B5](../../../functional_block_analog_capacitor/example/example_0439/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0440/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0251/README.md), [B8](../../../functional_block_analog_diode/example/example_0252/README.md), [B9](../../../functional_block_analog_diode/example/example_0253/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10K | [B10](../../../functional_block_analog_rail_bias/example/example_0553/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0554/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0555/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0556/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0557/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_0973/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP4 · 9 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0974/README.md) |
<!-- pattern-examples:end -->
