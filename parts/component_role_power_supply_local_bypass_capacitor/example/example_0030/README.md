<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Feather n RF52840 Sense

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0030 · 09ee16

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 10uF | 1 → GND, 2 → 3.3V | Recorded association with U1 at VDD on 3.3V | [B12](../../../functional_block_sensor_optical_apds9960/example/example_0001/README.md) |
| C1 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with IC3 at VDDIO on 3.3V | [B10](../../../functional_block_sensor_motion_lis3mdl/example/example_0002/README.md) |
| C9 | 10uF | 1 → GND, 2 → VBAT | Inferred association with U3 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
