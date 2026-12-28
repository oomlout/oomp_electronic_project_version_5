<!-- atlas-category:start -->
# SPI · Gator Log

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0173 · 5f6f15

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_gator_log_gator_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_serial/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_log_gator_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | ISP | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B14](../../../functional_block_programming_isp/example/example_0015/README.md) |
| U1 | ATMEGA328P_TQFP | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0022/README.md) |
| U3 | microSD Socket | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B12](../../../functional_block_memory_removable/example/example_0076/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Gator Log](summary.svg)](summary.svg)
<!-- atlas-category:end -->
