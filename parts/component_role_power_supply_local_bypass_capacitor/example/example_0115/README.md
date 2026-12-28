<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Motor Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0115 · 1d5247

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/README.md) · [Board pattern](../../../board_pattern_motor_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with IC1 at VCC on 3.3V | [B4](../../../functional_block_drive_motor_tb6612/example/example_0003/README.md) |
| C6 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with IC3 at VCC on 3.3V | [B5](../../../functional_block_drive_motor_tb6612/example/example_0004/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B6](../../../functional_block_drive_pwm_pca9685/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
