<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Motor HAT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0169 · 2cb754

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/README.md) · [Board pattern](../../../board_pattern_driver_i2c/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dc_stepper_motor_hat_pcb_adafruit_motor_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with IC1 at VCC on 3.3V | [B3](../../../functional_block_drive_motor_tb6612/example/example_0005/README.md) |
| C6 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with IC3 at VCC on 3.3V | [B4](../../../functional_block_drive_motor_tb6612/example/example_0006/README.md) |
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B2](../../../functional_block_controller_pwm_pca9685/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
