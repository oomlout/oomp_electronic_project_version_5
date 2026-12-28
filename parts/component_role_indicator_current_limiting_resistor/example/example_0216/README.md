<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit PWM Servo Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0216 · 46993b

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/README.md) · [Board pattern](../../../board_pattern_servo_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 470 | 1 → N$1, 2 → GND | Only LED1 and R10 share N$1 | [B8](../../../functional_block_indicator_status_power/example/example_0038/README.md) |
| R5 | 470 | 1 → N$19, 2 → GND | Only LED2 and R5 share N$19 | [B7](../../../functional_block_indicator_status_power/example/example_0037/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
