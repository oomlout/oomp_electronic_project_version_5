<!-- pattern-examples:start -->
# Adafruit BNO055 and BMP280 BFF · example_0011

[board_pattern_sensor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49)

[<img src="../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f03a49 modules">](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/README.md#inside-the-board)

Source · adafruit · f03a49 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0079/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp280/README.md) | U1 · BMP280<br>Local bypass C5 | [B2](../../../functional_block_sensor_environmental_bmp280/example/example_0005/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/bno055/README.md) | U$5 · IC1 | [B3](../../../functional_block_sensor_motion_bno055/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF · 0.1uF | [B4](../../../functional_block_analog_capacitor/example/example_0545/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0546/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0547/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0659/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0662/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0660/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0661/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R4 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0032/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | X1 · 32.768 KHz | [B12](../../../functional_block_clock_crystal/example/example_0062/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B13](../../../functional_block_configuration_strap/example/example_0385/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 3 × SOLDERJUMPER | [B14](../../../functional_block_configuration_address/example/example_0060/README.md), [B15](../../../functional_block_configuration_address/example/example_0127/README.md), [B16](../../../functional_block_configuration_address/example/example_0128/README.md) |
| [Header](../../../../navigation/functional_block/connector/header/README.md) | 2 × HEADER-1X7_CASTEL | [B17](../../../functional_block_connector_header/example/example_1204/README.md), [B18](../../../functional_block_connector_header/example/example_1205/README.md) |
<!-- pattern-examples:end -->
