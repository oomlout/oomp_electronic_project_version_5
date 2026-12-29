<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit 1.2in 7 segment

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0456 · 7c3364

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2in_7_segment_current/README.md) · [Board pattern](../../../board_pattern_display_seven_segment/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_backpacks_adafruit_1_2in_7_segment_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B1](../../../functional_block_display_led_driver_ht16k33/example/example_0010/README.md) |
| C2 | 10uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B1](../../../functional_block_display_led_driver_ht16k33/example/example_0010/README.md) |
| C3 | 10uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B1](../../../functional_block_display_led_driver_ht16k33/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
