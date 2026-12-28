<!-- atlas-category:start -->
# SPI · ESP32 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0356 · c6839c

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_plus_esp32_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_plus_esp32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_161X16_SM_SQ_NOSILK | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_2653/README.md) |
| U2 | ESP-WROOM-32NARROW | 29 → SCK, 30 → MOSI, 31 → MISO | Signal names on the same device | [B4](../../../functional_block_controller_module_esp32/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ESP32 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
