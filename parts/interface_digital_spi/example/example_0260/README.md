<!-- atlas-category:start -->
# SPI · SAMD21 Pro RF

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0260 · 94df72

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 30.48 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | CONN_09NO_SILK | 2 → MISO, 3 → MOSI, 4 → SCK | Signal names on the same connector | [B33](../../../functional_block_connector_header/example/example_2377/README.md) |
| U3 | RFM95W | SCK → SCK, MISO → MISO, MOSI → MOSI | Signal names on the same device | [B25](../../../functional_block_communication_radio/example/example_0019/README.md) |
| U4 | ATSAMD21G | 19 → MOSI, 20 → SCK, 21 → MISO | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atsamd21g/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SAMD21 Pro RF](summary.svg)](summary.svg)
<!-- atlas-category:end -->
