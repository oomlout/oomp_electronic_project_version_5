<!-- atlas-category:start -->
# SPI · Papa Soundie

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0027 · 12f2a8

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J6 | CONN_05 | 1 → SCK, 2 → MISO, 3 → MOSI | Signal names on the same connector | [B50](../../../functional_block_connector_header/example/example_1418/README.md) |
| U1 | ATMEGA328P_TQFP | 15 → MOSI, 16 → MISO, 17 → SCK | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328p/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Papa Soundie](summary.svg)](summary.svg)
<!-- atlas-category:end -->
