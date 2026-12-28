<!-- atlas-category:start -->
# SPI · Photon Micro OLED Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0335 · bccd8e

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_photon_oled_shield_photon_micro_oled_shield_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_oled/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_oled_shield_photon_micro_oled_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 62.23 × 35.56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | SPARK_PHOTONTEMPLATE_WIDE | 7 → MOSI, 8 → MISO, 9 → SCK, A3 → SCK, A4 → MISO, A5 → MOSI | Signal names on the same connector | [B11](../../../functional_block_connector_header_photon/example/example_0003/README.md) |
| OLED1 | OLED0.66 | 16 → D0/SCK, 17 → D1/MOSI, 18 → D2/MISO | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0028/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Photon Micro OLED Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
