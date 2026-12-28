<!-- atlas-category:start -->
# UART · Micro Mod Sno Processor

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0080 · 278db7

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_sno_processor_board_micro_mod_sno_processor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | FT230XQ | 2 → RX, 15 → TX | Signal names on the same device | [B15](../../../functional_block_communication_usb_uart_ft230/example/example_0001/README.md) |
| U1 | 10M08SA | C4 → Net-(U1G-NSTATUS_DIFFIO_RX_T24P), C5 → Net-(U1G-CONF_DONE_DIFFIO_RX_T24N), N4 → RX, N5 → TX | Signal names on the same device | [B3](../../../functional_block_controller_fpga_10m08/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod Sno Processor](summary.svg)](summary.svg)
<!-- atlas-category:end -->
