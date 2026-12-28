<!-- atlas-category:start -->
# SPI · Logomatic

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0150 · 510205

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md) · [Board pattern](../../../board_pattern_data_logger_storage/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 60.96 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USD_CONNECTOR | DI → MOSI0, DO → MISO0, SCLK → SCK0 | Signal names on the same connector | [B40](../../../functional_block_memory_removable/example/example_0073/README.md) |
| JP4 | M04PTH | 2 → MOSI1, 3 → MISO1, 4 → SCK1 | Signal names on the same connector | [B33](../../../functional_block_connector_header/example/example_1835/README.md) |
| U4 | LPC213X | 27 → SCK0, 29 → MISO0, 30 → MOSI0, 47 → SCK1, 53 → MISO1, 54 → MOSI1 | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_lpc21xx/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Logomatic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
