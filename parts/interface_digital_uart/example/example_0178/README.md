<!-- atlas-category:start -->
# UART · Micro Mod Teensy Lockable

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0178 · 521f34

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_teensy/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 17 → TX0/1, 19 → RX0/0, 20 → RX1/16/A2, 22 → TX1/17/A3, 41 → CAN_RX/30, 43 → CAN_TX/31 | Signal names on the same connector | [B22](../../../functional_block_connector_card_edge_micromod/example/example_0006/README.md) |
| U1 | IMXRT1062DV10X10 | C3 → CAN_TX/31, E4 → CAN_RX/30, G11 → RX0/0, J12 → TX1/17/A3, K10 → RX1/16/A2, M11 → TX0/1 | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_imxrt1062/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod Teensy Lockable](summary.svg)](summary.svg)
<!-- atlas-category:end -->
