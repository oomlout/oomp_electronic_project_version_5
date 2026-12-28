<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Eye Lights LED Glasses Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0427 · 848244

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → LED1, 2 → Net-(D2-PadA) | Only D2 and R2 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0180/README.md) |
| R3 | 1K | 1 → Net-(D3-PadC), 2 → Net-(U3-STAT) | Only D3 and R3 share Net-(D3-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0227/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
