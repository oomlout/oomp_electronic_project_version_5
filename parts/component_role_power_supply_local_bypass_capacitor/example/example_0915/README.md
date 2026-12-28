<!-- atlas-category:start -->
# Local bypass capacitor · adafruit tlc59711

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0915 · fd5afe

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/README.md) · [Board pattern](../../../board_pattern_lighting_led_driver/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tlc59711_breakout_pcb_adafruit_tlc59711_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1uF/50V | 1 → +15V, 2 → GND | Recorded association with IC1 at VCC on +15V | [B1](../../../functional_block_lighting_led_driver_tlc59711/example/example_0001/README.md) |
| C4 | 220uF+ | + → +15V, - → GND | Recorded association with IC1 at VCC on +15V | [B1](../../../functional_block_lighting_led_driver_tlc59711/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
