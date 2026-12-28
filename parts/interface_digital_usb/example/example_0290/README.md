<!-- atlas-category:start -->
# USB data · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0290 · c8cbe4

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 116.84 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | MicroB | D+1 → PSOC_D+_BUS, D-1 → PSOC_D-_BUS | Signal names on the same connector | [B71](../../../functional_block_connector_usb/example/example_0348/README.md) |
| JP2 | MicroB | D+1 → DEBUG_D+_BUS, D-1 → DEBUG_D-_BUS | Signal names on the same connector | [B72](../../../functional_block_connector_usb/example/example_0349/README.md) |
| U1 | CY8C5888AXI-LP096 | 35 → PSOC_D+_PAD, 36 → PSOC_D-_PAD | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_psoc5/example/example_0001/README.md) |
| U7 | CY8C5868LTI-LP039 | 22 → DEBUG_D+_PAD, 23 → DEBUG_D-_PAD | Signal names on the same device | [B89](../../../functional_block_programming_debug_controller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun Free So C2](summary.svg)](summary.svg)
<!-- atlas-category:end -->
