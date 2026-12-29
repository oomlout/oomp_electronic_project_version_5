<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit APDS9999 Proximity Light Color Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0230 · 3f3a63

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B6](../../../functional_block_sensor_optical_apds9999/example/example_0001/README.md) |
| C4 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B6](../../../functional_block_sensor_optical_apds9999/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
