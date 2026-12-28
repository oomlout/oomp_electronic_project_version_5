<!-- atlas-category:start -->
# JTAG · feather five

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0001 · 03505a

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_feather_risc_v_pcb_feather_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J8 | CONN_02X05 | 2 → /riscJTAG_TMS, 4 → /riscJTAG_TCK, 6 → /riscJTAG_TDO, 8 → /riscJTAG_TDI | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_0018/README.md) |
| U1 | E310-G000 | 13 → /riscJTAG_TCK, 14 → /riscJTAG_TDO, 15 → /riscJTAG_TMS, 16 → /riscJTAG_TDI | Signal names on the same device | [B40](../../../functional_block_unresolved_device/example/example_0002/README.md) |
| U5 | SAMD21E | 15 → /riscJTAG_TDO, 16 → /riscJTAG_TCK, 17 → /riscJTAG_TDI, 18 → /riscJTAG_TMS | Signal names on the same device | [B44](../../../functional_block_unresolved_device/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on feather five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
