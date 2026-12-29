<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Micro Lipo Charger

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0694 · bd5c0a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_charger_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_charger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0028/README.md) |
| C2 | 10uF | 1 → VBAT, 2 → GND | Recorded association with U1 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0028/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
