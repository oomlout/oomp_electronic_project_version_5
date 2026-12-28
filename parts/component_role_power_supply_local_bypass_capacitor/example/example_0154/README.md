<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Charlie Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0154 · 297563

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 10uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B2](../../../functional_block_drive_led_is31fl3731/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B2](../../../functional_block_drive_led_is31fl3731/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
