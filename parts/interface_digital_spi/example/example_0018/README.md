<!-- atlas-category:start -->
# SPI · Pioneer Kit Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0018 · 0cf8dd

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/README.md) · [Board pattern](../../../board_pattern_shield/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pioneer_io_t_kit_shield_pioneer_kit_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | M10" | 4 → MOSI, 5 → MISO, 6 → SCK | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_1391/README.md) |
| U2 | ARDUINO_UNO_R3_SHIELDUNO_R3_SHIELD_NOLABELS_LOCK | D11 → MOSI, D12 → MISO, D13 → SCK | Signal names on the same connector | [B7](../../../functional_block_connector_arduino/example/example_0030/README.md) |
| U3 | 74HC4050 | 5 → MOSI, 7 → SCK | Signal names on the same device | [B16](../../../functional_block_level_translation_integrated_74hc4050/example/example_0034/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Pioneer Kit Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
