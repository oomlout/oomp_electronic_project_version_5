<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit BMP580 Temperature and Pressure Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0409 · 712b5c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bmp5xx_temperature_and_pressure_sensor_pcb_adafruit_bmp580_temperature_and_pressure_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bmp5xx_temperature_and_pressure_sensor_pcb_adafruit_bmp580_temperature_and_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with IC1 at VDD on 3.3V | [B6](../../../functional_block_sensor_environmental_bmp580/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
