<!-- atlas-category:start -->
# UART · Spectacle Audio Output Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0467 · e46747

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | M06NO_SILK_NO_POP | 4 → RXI, 5 → TXO | Signal names on the same connector | [B44](../../../functional_block_connector_header/example/example_2333/README.md) |
| U1 | CY8C4146LQI-S422 | 13 → VS_TX, 14 → VS_RX, 21 → RXI, 22 → TXO | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_psoc/example/example_0003/README.md) |
| U5 | VS1000 | 26 → VS_TX, 27 → VS_RX | Signal names on the same device | [B41](../../../functional_block_audio_decoder_vs1000/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spectacle Audio Output Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
