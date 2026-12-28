<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit USB Power Gauge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0711 · c29c2f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_power_gauge_pcb_adafruit_usb_power_gauge_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_current/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_power_gauge_pcb_adafruit_usb_power_gauge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 10uF | 1 → VIN-, 2 → GND | Recorded association with IC3 at VCC on VIN- | [B3](../../../functional_block_controller_microcontroller_attiny85/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
