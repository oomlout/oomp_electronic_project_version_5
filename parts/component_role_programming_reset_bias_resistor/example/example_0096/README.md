<!-- atlas-category:start -->
# Reset bias resistor · Metro THM+LDO CP2104

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0096 · 472399

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_cp2104_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10K | 1 → RESET, 2 → VCCIO | Reset connected to VCCIO | [B48](../../../functional_block_programming_reset_bias/example/example_0016/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
