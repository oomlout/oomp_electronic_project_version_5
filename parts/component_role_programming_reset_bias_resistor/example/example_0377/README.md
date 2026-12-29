<!-- atlas-category:start -->
# Reset bias resistor · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0377 · b15559

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → +3V3, 2 → RST | Reset connected to +3V3 | [B4](../../../functional_block_programming_debug_port/example/example_0063/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
