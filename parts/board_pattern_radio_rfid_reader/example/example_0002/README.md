<!-- pattern-examples:start -->
# Qwiic RFID IDXXLA · example_0002

[board_pattern_radio_rfid_reader](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ad1466 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/README.md#inside-the-board)

Source · sparkfun · ad1466 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Low side transistor](../../../../navigation/functional_block/drive/low_side_transistor/README.md) | Q1 · 600mA/40V | [B1](../../../functional_block_drive_low_side_transistor/example/example_0009/README.md) |
| [Output pullup](../../../../navigation/functional_block/configuration/output_pullup/README.md) | R1 · 10k | [B2](../../../functional_block_configuration_output_pullup/example/example_0010/README.md) |
| [Qwiic · I²C](../../../../navigation/functional_block/connector/i2c/qwiic/README.md) | J2 · QWIIC_CONNECTORJS-1MM | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0141/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0266/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny84/README.md) | U1 · ATTINY84-ARDUINO<br>Local bypass C1 (inferred) | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0007/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Rfid](../../../../navigation/functional_block/communication/rfid/README.md) | U2 · ID-12/20SMD | [B7](../../../functional_block_communication_rfid/example/example_0002/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP7 · ADR | [B8](../../../functional_block_configuration_address/example/example_0226/README.md) |
| [RFID antenna 1 header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | 2 × 1 pads | [B9](../../../functional_block_connector_header/example/example_2487/README.md), [B11](../../../functional_block_connector_header/example/example_2488/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B10](../../../functional_block_connector_header/example/example_2484/README.md), [B12](../../../functional_block_connector_header/example/example_1803/README.md) |
| [Isp](../../../../navigation/functional_block/programming/isp/README.md) | J8 · AVR_SPI_PROG_3X2TESTPOINTS | [B14](../../../functional_block_programming_isp/example/example_0025/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R2 · 10k | [B15](../../../functional_block_programming_reset_bias/example/example_0095/README.md) |
<!-- pattern-examples:end -->
