<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit LED Arcade Button 1x4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0047 · 0f0c32

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/README.md) · [Board pattern](../../../board_pattern_input_arcade_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_led_arcade_button_1x4_pcb_adafruit_led_arcade_button_1x4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with IC2 at VDD on VCC | [B8](../../../functional_block_controller_microcontroller_attiny8/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with IC2 at VDD on VCC | [B8](../../../functional_block_controller_microcontroller_attiny8/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
