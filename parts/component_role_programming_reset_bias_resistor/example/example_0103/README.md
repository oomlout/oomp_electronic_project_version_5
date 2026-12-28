<!-- atlas-category:start -->
# Reset bias resistor · Serial 7 Segment Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0103 · 4bd26a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RESET, 2 → VCC | Reset connected to VCC | [B2](../../../functional_block_programming_reset/example/example_0139/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
