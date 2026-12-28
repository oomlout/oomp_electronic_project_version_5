<!-- atlas-category:start -->
# SPI · micro SD Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0239 · 85d77b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current/README.md) · [Board pattern](../../../board_pattern_storage_shield_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | AVR_SPI_PRG_6NS | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B15](../../../functional_block_programming_debug_port/example/example_0037/README.md) |
| JP5 | M10" | 4 → MOSI, 5 → MISO, 6 → SCK | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_2223/README.md) |
| U2 | ARDUINO_R3_SHIELDNOLABELS | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B4](../../../functional_block_connector_arduino/example/example_0046/README.md) |
| U3 | HEX_CONVERTER | 5 → MOSI, 7 → SCK | Signal names on the same device | [B10](../../../functional_block_level_translation_integrated/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on micro SD Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
