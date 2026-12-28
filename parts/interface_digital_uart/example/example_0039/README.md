<!-- atlas-category:start -->
# UART · Papa Soundie

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0039 · 12f2a8

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_papa_soundie_audio_player_papa_soundie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | CONN_02 | 1 → VS_TX, 2 → VS_RX | Signal names on the same connector | [B44](../../../functional_block_connector_header/example/example_1413/README.md) |
| J4 | 6_PIN_SERIAL_TARGETSILK | P$2 → TXO, P$3 → RXI | Signal names on the same connector | [B51](../../../functional_block_connector_header_uart/example/example_0001/README.md) |
| U1 | ATMEGA328P_TQFP | 30 → RXI, 31 → TXO | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atmega328p/example/example_0002/README.md) |
| U2 | VS1000D | 26 → VS_TX, 27 → VS_RX | Signal names on the same device | [B39](../../../functional_block_audio_decoder_vs1000d/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Papa Soundie](summary.svg)](summary.svg)
<!-- atlas-category:end -->
