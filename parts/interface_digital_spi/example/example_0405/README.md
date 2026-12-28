<!-- atlas-category:start -->
# SPI · Qwiic Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0405 · eb0a75

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 26.67 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICRO-SD | DI → MOSI, DO → MISO, SCLK → SCK | Signal names on the same connector | [B11](../../../functional_block_memory_removable/example/example_0105/README.md) |
| J5 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B13](../../../functional_block_programming_isp/example/example_0015/README.md) |
| U2 | ATMEGA328P | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0043/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Qwiic Open Log](summary.svg)](summary.svg)
<!-- atlas-category:end -->
