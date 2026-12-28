<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit INA219 STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0634 · ad9943

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0226/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1µF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B5](../../../functional_block_sensor_current_ina219/example/example_0003/README.md) |
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with U1 at VCC on VCC | [B5](../../../functional_block_sensor_current_ina219/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
