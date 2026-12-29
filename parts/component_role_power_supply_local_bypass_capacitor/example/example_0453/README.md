<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit 2.7in Sharp Memory Display

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0453 · 7b6d64

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/README.md) · [Board pattern](../../../board_pattern_display_memory_lcd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1µF | 1 → AVDD, 2 → AGND | Recorded association with IC1 at VDDA on AVDD | [B3](../../../functional_block_display_panel/example/example_0023/README.md) |
| C3 | 1µF | 1 → 5.0V, 2 → GND | Recorded association with IC1 at VDD on 5.0V | [B3](../../../functional_block_display_panel/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
