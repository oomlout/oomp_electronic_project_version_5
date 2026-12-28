<!-- atlas-category:start -->
# I²C · Red Board Edge

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0518 · 80114c

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_edge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ADC4 | CONN_04 | 3 → /HI_SCL, 4 → /HI_SDA | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_2193/README.md) |
| J17 | QWIIC_CONNECTORJS-1MM | 3 → /SDA, 4 → /SCL | Signal names on the same connector | [B34](../../../functional_block_connector_i2c/example/example_0012/README.md) |
| U4 | ATMEGA328 | 27 → /HI_SDA, 28 → /HI_SCL | Signal names on the same device | [B60](../../../functional_block_controller_microcontroller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Red Board Edge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
