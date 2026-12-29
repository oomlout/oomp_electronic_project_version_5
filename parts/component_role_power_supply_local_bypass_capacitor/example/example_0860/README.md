<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit AHT20 Temperature &amp; Humidity

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0860 · f15f3f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_aht20_pcb_adafruit_aht20_temperature_humidity_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_humidity/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_aht20_pcb_adafruit_aht20_temperature_humidity_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B3](../../../functional_block_sensor_environmental_aht20/example/example_0002/README.md) |
| C6 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B3](../../../functional_block_sensor_environmental_aht20/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
