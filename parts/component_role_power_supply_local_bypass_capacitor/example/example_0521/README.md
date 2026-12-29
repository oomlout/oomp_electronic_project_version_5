<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MAX31856

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0521 · 90b439

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermocouple/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at DVDD on 3.3V | [B1](../../../functional_block_sensor_thermocouple_max31856/example/example_0001/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at AVDD on 3.3V | [B1](../../../functional_block_sensor_thermocouple_max31856/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
