<!-- atlas-category:start -->
# UART · Gram Piano

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0409 · c5c9af

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/README.md) · [Board pattern](../../../board_pattern_audio_piano/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gram_piano_gram_piano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 170.18 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP9 | Program | 2 → TX-O, 3 → RX-I | Signal names on the same connector | [B11](../../../functional_block_connector_uart/example/example_0036/README.md) |
| U3 | ATMEGA328P_PDIP_EZ | 2 → RX-I, 3 → TX-O | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atmega328/example/example_0036/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Gram Piano](summary.svg)](summary.svg)
<!-- atlas-category:end -->
