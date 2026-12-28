<!-- atlas-category:start -->
# Local bypass capacitor · 16x8 mono LED Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0829 · e718e4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_16x8_mono_led_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → VDD, 2 → GND | Inferred association with U2 at VDD on VDD | [B3](../../../functional_block_display_led_driver_ht16k33/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
