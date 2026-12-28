<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit 5in HDMI Backpack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0480 · 84953d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → AGND, 2 → N$55 | Recorded association with IC1 at VDD on N$55 | [B2](../../../functional_block_input_touch_ar1100/example/example_0004/README.md) |
| C20 | 0.1uF | 1 → 5.0V, 2 → GND | Inferred association with U2 at VCC on 5.0V | [B45](../../../functional_block_memory_eeprom_24lc02/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
