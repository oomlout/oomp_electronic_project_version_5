<!-- atlas-category:start -->
# I²C · Tiny Reflow Controller

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0460 · 72705e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md) · [Board pattern](../../../board_pattern_controller_reflow/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | Conn_01x04 | 1 → /SDA, 2 → /SCL | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_1286/README.md) |
| U1 | ATMEGA328P-MU | 27 → /SDA, 28 → /SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Tiny Reflow Controller](summary.svg)](summary.svg)
<!-- atlas-category:end -->
