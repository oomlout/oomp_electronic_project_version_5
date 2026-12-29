<!-- atlas-category:start -->
# SPI · Qwiic Spectral Sensor AS7265x

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0074 · 2e133d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_spectral_sensor_as7265x_qwiic_spectral_sensor_as7265x_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.5599 × 40.6399 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | Flash Programming | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B18](../../../functional_block_programming_test_points/example/example_0001/README.md) |
| U1 | AS72651 | 3 → SCK, 4 → MOSI, 5 → MISO | Signal names on the same device | [B10](../../../functional_block_sensor_optical_as72651/example/example_0001/README.md) |
| U2 | 4MB Flash | 2 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same device | [B16](../../../functional_block_memory_flash/example/example_0049/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Qwiic Spectral Sensor AS7265x](summary.svg)](summary.svg)
<!-- atlas-category:end -->
