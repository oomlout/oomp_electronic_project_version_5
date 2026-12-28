<!-- atlas-category:start -->
# Indicator LED · Adafruit Ultimate GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0494 · 89a165

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | red | A → FIX, C → N$2 | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0189/README.md) |
| LED4 | yellow | A → N$8, C → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0190/README.md) |
| LED5 | green | A → N$150, C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_status_power/example/example_0067/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
