<!-- atlas-category:start -->
# Reset bias resistor · Lily Pad Dev

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0302 · d5a61f

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → RST, 2 → VCC | Reset connected to VCC | [B19](../../../functional_block_analog_rail_bias/example/example_1900/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
