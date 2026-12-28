<!-- atlas-category:start -->
# SPI · Adafruit Feather M0 Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0140 · 4da17b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X16ROUND | 4 → MISO, 5 → MOSI, 6 → SCK | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0421/README.md) |
| U$4 | ATSAMD21G18_QFN | 19 → MOSI, 20 → SCK, 21 → MISO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21g18qfn/example/example_0004/README.md) |
| X4 | microsd | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same connector | [B15](../../../functional_block_memory_removable/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Feather M0 Adalogger](summary.svg)](summary.svg)
<!-- atlas-category:end -->
