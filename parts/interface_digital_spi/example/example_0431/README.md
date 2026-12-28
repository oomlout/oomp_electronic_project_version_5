<!-- atlas-category:start -->
# SPI · Qwiic Solid State Relay

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0431 · f5e937

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/README.md) · [Board pattern](../../../board_pattern_relay_controller_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 185.42 × 91.44 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_041X04_NO_SILK | 1 → SCL/SCK, 2 → SDA/MOSI | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0026/README.md) |
| J2 | Qwiic Right Angle | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0026/README.md) |
| J3 | Qwiic Right Angle | 3 → SDA/MOSI, 4 → SCL/SCK | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0026/README.md) |
| J9 | AVR_SPI_PROG_3X2TESTPOINTS | 1 → MISO, 3 → SCL/SCK, 4 → SDA/MOSI | Signal names on the same connector | [B16](../../../functional_block_programming_isp/example/example_0010/README.md) |
| U4 | ATTINY84-ARDUINO | 7 → SDA/MOSI, 8 → MISO, 9 → SCL/SCK | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_attiny84/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Qwiic Solid State Relay](summary.svg)](summary.svg)
<!-- atlas-category:end -->
