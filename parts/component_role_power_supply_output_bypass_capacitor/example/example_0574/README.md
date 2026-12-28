<!-- atlas-category:start -->
# Output bypass capacitor · Qwiic MP3 Trigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0574 · ea41bb

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0045/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0053/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
