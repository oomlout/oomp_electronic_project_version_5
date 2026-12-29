<!-- atlas-category:start -->
# SWD · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0163 · b15559

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.025 × 74 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATSAMD21G18A-MU | 45 → SWCLK, 46 → SWDIO | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| J2 | SWD-2X5-SMD | SWCLK → SWCLK, SWDIO → SWDIO | Signal names on the same connector | [B4](../../../functional_block_programming_debug_port/example/example_0063/README.md) |
| J3 | SWD-1X5-SMDNC | 5-SWDIO → SWDIO, 4-SWDCLK → SWCLK | Signal names on the same connector | [B4](../../../functional_block_programming_debug_port/example/example_0063/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on CO2-Ampel-Pro_v12](summary.svg)](summary.svg)
<!-- atlas-category:end -->
