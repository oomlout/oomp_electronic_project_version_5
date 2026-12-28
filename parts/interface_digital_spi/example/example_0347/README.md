<!-- atlas-category:start -->
# SPI · Adafruit MONSTER M4 SK

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0347 · c32ede

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 118.115 × 48.26 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | ATSAMD51G_TQFN48 | 19 → QSPI_SCK, 21 → D7_RIGHTTFT_MOSI, 22 → D8_RIGHTTFT_SCK, 47 → D11_LEFTTFT_MOSI, 48 → D12_LEFTTFT_SCK | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0003/README.md) |
| JP1 | HEADER-1X9_JSTSH | 5 → D11_LEFTTFT_MOSI, 6 → D12_LEFTTFT_SCK | Signal names on the same connector | [B55](../../../functional_block_connector_jst/example/example_0063/README.md) |
| JP2 | HEADER-1X9_JSTSH | 4 → D12_LEFTTFT_SCK, 5 → D11_LEFTTFT_MOSI | Signal names on the same connector | [B56](../../../functional_block_connector_jst/example/example_0064/README.md) |
| TFT1 | DISP_TFT_1.54IN_240X240_22P | 17 → D12_LEFTTFT_SCK, 21 → D11_LEFTTFT_MOSI | Signal names on the same device | [B1](../../../functional_block_display_panel/example/example_0037/README.md) |
| TFT2 | DISP_TFT_1.54IN_240X240_22P | 17 → D8_RIGHTTFT_SCK, 21 → D7_RIGHTTFT_MOSI | Signal names on the same device | [B2](../../../functional_block_display_panel/example/example_0038/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit MONSTER M4 SK](summary.svg)](summary.svg)
<!-- atlas-category:end -->
