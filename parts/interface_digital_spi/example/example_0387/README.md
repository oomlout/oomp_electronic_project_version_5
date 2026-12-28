<!-- atlas-category:start -->
# SPI · Adafruit VS1053 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0387 · e029f8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_vs1053_breakout_pcb_adafruit_vs1053_breakout_current/README.md) · [Board pattern](../../../board_pattern_audio_codec/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_vs1053_breakout_pcb_adafruit_vs1053_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.6352 × 57.709 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 2908-05WB-M6 | 3 → MOSI_3V, 5 → SCLK_3V, 7 → MISO | Signal names on the same device | [B16](../../../functional_block_memory_removable/example/example_0048/README.md) |
| JP2 | HEADER-1X16ROUND | 10 → MISO, 11 → MOSI_5V, 12 → SCLK_5V | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1120/README.md) |
| U1 | VS1053B | 28 → SCLK_3V, 29 → MOSI_3V, 30 → MISO | Signal names on the same device | [B12](../../../functional_block_audio_codec_vs1053b/example/example_0002/README.md) |
| U3 | 74HC4050D | 4 → MOSI_3V, 5 → MOSI_5V, 6 → SCLK_3V, 7 → SCLK_5V | Signal names on the same device | [B15](../../../functional_block_level_translation_integrated_74hc4050/example/example_0030/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit VS1053 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
