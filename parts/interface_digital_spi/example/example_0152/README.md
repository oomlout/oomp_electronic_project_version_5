<!-- atlas-category:start -->
# SPI · OpenLog

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0152 · 51fca1

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_open_log_openlog_current/README.md) · [Board pattern](../../../board_pattern_data_logger_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_openlog_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 15.24 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ATMEGA328P_TQFP | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0018/README.md) |
| U3 | microSD Socket | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B8](../../../functional_block_memory_removable/example/example_0076/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on OpenLog](summary.svg)](summary.svg)
<!-- atlas-category:end -->
