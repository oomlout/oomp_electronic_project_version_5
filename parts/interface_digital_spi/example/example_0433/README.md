<!-- atlas-category:start -->
# SPI · Adafruit VS1053 Headphone Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0433 · f6776d

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_audio_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | 2908-05WB-M6 | 3 → MOSI, 5 → SCLK, 7 → MISO | Signal names on the same device | [B26](../../../functional_block_memory_removable/example/example_0041/README.md) |
| JP3 | HEADER-1X13 | 4 → MISO, 5 → MOSI, 6 → SCLK | Signal names on the same connector | [B21](../../../functional_block_connector_header/example/example_1238/README.md) |
| MS1 | FEATHERWING_NODIM | 11 → SCLK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B19](../../../functional_block_connector_feather/example/example_0032/README.md) |
| U1 | VS1053B | 28 → SCLK, 29 → MOSI, 30 → MISO | Signal names on the same device | [B15](../../../functional_block_audio_codec_vs1053/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit VS1053 Headphone Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
