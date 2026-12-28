<!-- atlas-category:start -->
# SPI · sparkfun 9dof razor imu

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0396 · e43454

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md) · [Board pattern](../../../board_pattern_data_logger_inertial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 31.75 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USD_CONNECTOR | DI → SD_MOSI, DO → SD_MISO, SCLK → SD_SCK | Signal names on the same connector | [B25](../../../functional_block_memory_removable/example/example_0100/README.md) |
| U4 | ATSAMD21G-A | 19 → SD_MOSI, 20 → SD_SCK, 21 → SD_MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on sparkfun 9dof razor imu](summary.svg)](summary.svg)
<!-- atlas-category:end -->
