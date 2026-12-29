<!-- pattern-examples:start -->
# Adafruit HMC5883 L Compass · example_0007

[board_pattern_sensor_magnetic_field](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b879c5)

[<img src="../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b879c5 modules">](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/README.md#inside-the-board)

Source · adafruit · b879c5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_hmc5883_mag_compass_sensor_pcb_adafruit_hmc5883_l_compass_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0047/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0048/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3V<br>Input bypass C5 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0024/README.md) |
| [Magnetic sensor](../../../../navigation/functional_block/sensor/magnetic/hmc5883/README.md) | U1 · HMC5883L-T | [B4](../../../functional_block_sensor_magnetic_hmc5883/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.22uF · 4.7uF | [B5](../../../functional_block_analog_capacitor/example/example_0428/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0429/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0957/README.md) |
<!-- pattern-examples:end -->
