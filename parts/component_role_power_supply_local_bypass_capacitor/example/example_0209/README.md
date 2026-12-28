<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Servo HAT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0209 · 382da2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/README.md) · [Board pattern](../../../board_pattern_driver_i2c/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B2](../../../functional_block_controller_pwm_pca9685/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
