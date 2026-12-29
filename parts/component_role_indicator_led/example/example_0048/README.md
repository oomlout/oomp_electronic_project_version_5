<!-- atlas-category:start -->
# Indicator LED · Adafruit BQ24074

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0048 · 0edc6b

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bq24074_pcb_adafruit_bq24074_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | GREEN | A → OUT, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_power_good/example/example_0002/README.md) |
| D3 | RED | A → OUT, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_status_charge/example/example_0003/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
