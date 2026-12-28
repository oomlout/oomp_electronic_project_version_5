<!-- atlas-category:start -->
# Reset bias resistor · Monochron Ratt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0065 · 31474c

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_monochron_monochron_ratt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10K | 1 → VCC, 2 → RST | Reset connected to VCC | [B12](../../../functional_block_analog_rail_bias/example/example_0154/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
