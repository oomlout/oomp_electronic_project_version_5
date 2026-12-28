<!-- atlas-category:start -->
# SPI · AVR ISP Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0154 · 52b35e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_isp_shield_avr_isp_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | AVR-MEGA-PZIF_SOCKET | 17 → MOSI, 18 → MISO, 19 → SCK, 25 → MOSI, 26 → MISO, 27 → SCK | Signal names on the same connector | [B11](../../../functional_block_connector_socket/example/example_0003/README.md) |
| J1 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B9](../../../functional_block_connector_header_isp/example/example_0006/README.md) |
| U$9 | AVR_SPI_PROG | 1 → MOSI, 7 → SCK, 9 → MISO | Signal names on the same connector | [B10](../../../functional_block_connector_header_isp/example/example_0007/README.md) |
| U1 | ARDUINO_SHIELDLABEL | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B8](../../../functional_block_connector_header_arduino/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on AVR ISP Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
