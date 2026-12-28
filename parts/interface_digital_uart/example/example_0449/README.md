<!-- atlas-category:start -->
# UART · The Flying Jalapeno

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0449 · d8718e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/README.md) · [Board pattern](../../../board_pattern_controller_test_fixture/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_the_flying_jalapeno_the_flying_jalapeno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.66 × 72.39 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP4 | 2x30 RA FEMALE HEADER | 20 → TX3, 21 → TX2, 22 → TX1, 50 → RX3, 51 → RX2, 52 → RX1 | Signal names on the same connector | [B67](../../../functional_block_connector_header/example/example_2758/README.md) |
| U1 | ATMEGA2560AU | 2 → RX0, 3 → TX0, 12 → RX2, 13 → TX2, 45 → RX1, 46 → TX1, 63 → RX3, 64 → TX3 | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega2560/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on The Flying Jalapeno](summary.svg)](summary.svg)
<!-- atlas-category:end -->
