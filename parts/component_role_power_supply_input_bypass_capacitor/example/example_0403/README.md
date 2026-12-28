<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit 128x64 OLED Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0403 · b35e43

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VIN on 3.3V | [B3](../../../functional_block_power_supply_switching_converter_boost/example/example_0007/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
