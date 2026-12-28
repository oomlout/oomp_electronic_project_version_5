<!-- atlas-category:start -->
# SPI · CC3000 Wi Fi Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0378 · d93c28

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_cc3000_wi_fi_shield_cc3000_wi_fi_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 64.77 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | M10NO_SILK | 4 → MOSI_5V, 5 → MISO_3.3V, 6 → SCK_5V | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_2761/README.md) |
| JP4 | AVR_SPI_PRG_6PTH | 1 → MISO_3.3V, 3 → SCK_5V, 4 → MOSI_5V | Signal names on the same connector | [B20](../../../functional_block_connector_header_isp/example/example_0013/README.md) |
| U2 | ARDUINO_R3_SHIELDNOLABELS | D11 → MOSI_5V, D12 → MISO_3.3V, D13 → SCK_5V | Signal names on the same connector | [B19](../../../functional_block_connector_header_arduino/example/example_0032/README.md) |
| U3 | 74HC4050 | 11 → MOSI_5V, 12 → MOSI_3.3V, 14 → SCK_5V, 15 → SCK_3.3V | Signal names on the same device | [B21](../../../functional_block_level_translation_integrated_74hc4050/example/example_0040/README.md) |
| U4 | USD-SOCKETNEW | 3 → MOSI_3.3V, 5 → SCK_3.3V, 7 → MISO_3.3V | Signal names on the same device | [B23](../../../functional_block_memory_removable/example/example_0099/README.md) |
| U5 | CC3000 | P$13 → WIFI_MISO, P$15 → MOSI_3.3V, P$17 → SCK_3.3V | Signal names on the same device | [B12](../../../functional_block_communication_radio/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on CC3000 Wi Fi Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
