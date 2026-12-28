<!-- atlas-category:start -->
# SPI · ISP Pogo Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0372 · d278ad

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_isp_pogo_board_isp_pogo_board_current/README.md) · [Board pattern](../../../board_pattern_programming_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_isp_pogo_board_isp_pogo_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | M03X2POGO_PINS | P$1 → MISO, P$3 → SCK, P$4 → MOSI | Signal names on the same connector | [B2](../../../functional_block_connector_contact/example/example_0405/README.md) |
| J2 | AVR_SPI_PRG_6NS | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B5](../../../functional_block_programming_debug_port/example/example_0054/README.md) |
| JP1 | M06POLAR | 2 → MOSI, 5 → SCK, 6 → MISO | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_2709/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ISP Pogo Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
