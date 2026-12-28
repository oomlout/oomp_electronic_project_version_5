<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MONSTER M4 SK

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0712 · c32ede

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 1uF | 1 → +3V3, 2 → GND | Recorded association with IC3 at VDDIO on +3V3 | [B11](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0003/README.md) |
| C28 | 1uF | 1 → +3V3, 2 → GND | Recorded association with IC4 at VDD on +3V3 | [B15](../../../functional_block_sensor_motion_lis3dh/example/example_0010/README.md) |
| C27 | 10µF | 1 → VBAT, 2 → GND | Inferred association with U3 at VBAT on VBAT | [B48](../../../functional_block_battery_charger/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
