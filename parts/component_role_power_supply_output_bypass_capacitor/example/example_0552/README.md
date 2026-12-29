<!-- atlas-category:start -->
# Output bypass capacitor · BLM Badge

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0552 · e2dc2f

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_blm_badge_pcb_blm_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at OUT on 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0060/README.md) |
| C6 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VOUT on 3.3V | [B2](../../../functional_block_power_supply_switching_converter_boost_tps61023/example/example_0004/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
