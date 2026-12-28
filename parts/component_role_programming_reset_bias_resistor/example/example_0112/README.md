<!-- atlas-category:start -->
# Reset bias resistor · Logomatic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0112 · 510205

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/README.md) · [Board pattern](../../../board_pattern_data_logger_storage/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_logomatic_logomatic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → RST, 2 → VCC | Reset connected to VCC | [B20](../../../functional_block_analog_rail_bias/example/example_1257/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
