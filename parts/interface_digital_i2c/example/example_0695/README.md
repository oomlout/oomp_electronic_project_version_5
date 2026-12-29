<!-- atlas-category:start -->
# I²C · Qwiic RFID IDXXLA

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0695 · ad1466

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/README.md) · [Board pattern](../../../board_pattern_radio_rfid_reader/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 30.48 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | QWIIC_CONNECTORJS-1MM | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0141/README.md) |
| J3 | PTH | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0141/README.md) |
| J4 | QWIIC_CONNECTORJS-1MM | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0141/README.md) |
| J8 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL/SCK, 4 → SDA/MOSI | Signal names on the same connector | [B14](../../../functional_block_programming_isp/example/example_0025/README.md) |
| U1 | ATTINY84-ARDUINO | 7 → SDA/MOSI, 9 → SCL/SCK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Qwiic RFID IDXXLA](summary.svg)](summary.svg)
<!-- atlas-category:end -->
