<!-- atlas-category:start -->
# SPI · Spark Fun Qwiic Soil Moisture Sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0360 · c89b5c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_moisture_soil/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 60.96 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ICSP1 | 3x2 M | 1 → MISO, 3 → SCL/SCK, 4 → SDA/MOSI | Signal names on the same device | [B8](../../../functional_block_programming_debug_port/example/example_0053/README.md) |
| J1 | JST-SH-4P-1.0 | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0166/README.md) |
| U1 | Tiny85-20-SMT | 5 → SDA/MOSI, 6 → MISO, 7 → SCL/SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_attiny85/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Spark Fun Qwiic Soil Moisture Sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
