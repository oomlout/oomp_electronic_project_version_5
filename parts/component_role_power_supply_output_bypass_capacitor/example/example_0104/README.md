<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 3.5 inch 480x320 Capacitive Touch Display

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0104 · 295755

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5_inch_480x320_capacitive_touch_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → VCC, 2 → GND | Recorded association with U4 at OUT on VCC | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0011/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
