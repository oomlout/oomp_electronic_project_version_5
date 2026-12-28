<!-- atlas-category:start -->
# SWD · buspirate5_hardware

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [SWD](../../README.md)

interface_programming_swd · example_0093 · a452a8

A debug clock and bidirectional data line connect to the target.

[Board overview](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_dangerousprototypes_buspirate5_hardware_5_rev10a/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 80 × 80.154 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J201 | Conn_01x03 | 2 → SWDIO, 3 → SWCLK | Signal names on the same connector | [B138](../../../functional_block_connector_header_swd/example/example_0009/README.md) |
| U103 | RP2040 | 24 → SWCLK, 25 → SWDIO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SWD on buspirate5_hardware](summary.svg)](summary.svg)
<!-- atlas-category:end -->
