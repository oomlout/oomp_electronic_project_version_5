<!-- atlas-category:start -->
# UART · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0335 · a081ce

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | DAPLINK_KL26Z128VFM4 | 24 → TGT_TX, 25 → TGT_RX | Signal names on the same device | [B50](../../../functional_block_programming_debug_controller/example/example_0002/README.md) |
| U2 | ARTEMIS_MODULESMD | RXI-0 → TGT_RX, TXO-0 → TGT_TX | Signal names on the same device | [B10](../../../functional_block_controller_module_artemis/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Artemis Dev Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
