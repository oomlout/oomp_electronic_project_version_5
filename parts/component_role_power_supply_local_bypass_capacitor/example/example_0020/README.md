<!-- atlas-category:start -->
# Local bypass capacitor · DS1841

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0020 · 073f53

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ds1841_pcb_ds1841_current/README.md) · [Board pattern](../../../board_pattern_analog_potentiometer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ds1841_pcb_ds1841_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with IC1 at VCC on VCC | [B1](../../../functional_block_analog_potentiometer_ds1841/example/example_0001/README.md) |
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with IC1 at VCC on VCC | [B1](../../../functional_block_analog_potentiometer_ds1841/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
