<!-- atlas-category:start -->
# UART · fabfm

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0385 · b5deec

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/README.md) · [Board pattern](../../../board_pattern_radio_fm/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_fab_fm_kit_fabfm_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76 × 76 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | ATMEGA328P_PDIP_EZ_PB0 | 2 → RX, 3 → TX | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0034/README.md) |
| JP1 | FTDI_BASICPTH | RXI → TX, TXO → RX | Signal names on the same connector | [B11](../../../functional_block_connector_uart/example/example_0033/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on fabfm](summary.svg)](summary.svg)
<!-- atlas-category:end -->
