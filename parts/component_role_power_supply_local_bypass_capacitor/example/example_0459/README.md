<!-- atlas-category:start -->
# Local bypass capacitor · Pixie

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0459 · 7d7007

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/README.md) · [Board pattern](../../../board_pattern_lighting_rgb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pixie_3_w_smart_led_pcb_pixie_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 22uF,6.3V | 1 → Net-(IC1-VDD), 2 → DGND | Recorded association with IC1 at VDD on Net-(IC1-VDD) | [B1](../../../functional_block_controller_microcontroller_pic12/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
