<!-- atlas-category:start -->
# SWD · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0091 · a081ce

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CORTEX_JTAG_DEBUG_MINIMUM_PTH | 2 → TGT_SWDIO, 4 → TGT_SWCLK | Signal names on the same connector | [B40](../../../functional_block_connector_header_swd/example/example_0030/README.md) |
| J3 | CORTEX_JTAG_DEBUG_PTH | 2 → INTFC_SWDIO, 4 → INTFC_SWDCLK | Signal names on the same connector | [B41](../../../functional_block_connector_header_swd/example/example_0031/README.md) |
| U1 | DAPLINK_KL26Z128VFM4 | 10 → INTFC_SWDCLK, 13 → INTFC_SWDIO, 27 → TGT_SWDIO | Signal names on the same device | [B50](../../../functional_block_programming_debug_controller/example/example_0002/README.md) |
| U2 | ARTEMIS_MODULESMD | SWDCK → TGT_SWCLK, SWDIO → TGT_SWDIO | Signal names on the same device | [B10](../../../functional_block_controller_module_artemis/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on Artemis Dev Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
