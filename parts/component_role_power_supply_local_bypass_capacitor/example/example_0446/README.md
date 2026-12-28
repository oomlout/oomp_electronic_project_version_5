<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit n RF52 Bluefruit Feather

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0446 · 7a1676

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_n_rf52_bluefruit_feather_pcb_adafruit_n_rf52_bluefruit_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B5](../../../functional_block_controller_module_mdbt42/example/example_0001/README.md) |
| C5 | 10µF | 1 → VBAT, 2 → GND | Inferred association with U3 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
