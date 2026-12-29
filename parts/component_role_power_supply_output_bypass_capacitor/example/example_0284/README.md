<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit STCC4 and SHT41 CO2 Temperature and Humidity Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0284 · 758303

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at OUT on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0021/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
