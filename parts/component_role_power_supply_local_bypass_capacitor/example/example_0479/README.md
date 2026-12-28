<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Eye Lights LED Glasses Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0479 · 848244

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with IC4 at VDD on 3.3V | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0005/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with IC4 at VDDIO on 3.3V | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0005/README.md) |
| C8 | 10uF | 1 → GND, 2 → 3.3V | Inferred association with IC2 at VCC on 3.3V | [B29](../../../functional_block_memory_flash/example/example_0017/README.md) |
| C9 | 10uF | 1 → GND, 2 → VBAT | Inferred association with U3 at VBAT on VBAT | [B1](../../../functional_block_battery_charger/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
