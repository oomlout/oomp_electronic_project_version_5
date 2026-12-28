<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Hallowing M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0094 · 1823f8

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C23 | 1uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VDD on +3V3 | [B10](../../../functional_block_sensor_motion_msa301/example/example_0002/README.md) |
| C30 | 10uF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VDDIO on +3V3 | [B10](../../../functional_block_sensor_motion_msa301/example/example_0002/README.md) |
| C17 | 10µF | 1 → VBAT, 2 → GND | Inferred association with U7 at VBAT on VBAT | [B37](../../../functional_block_battery_charger/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
