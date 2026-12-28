<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun AVR Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0606 · a7d846

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with IC1 at VCC on VCC | [B1](../../../functional_block_controller_microcontroller_attiny85/example/example_0011/README.md) |
| C4 | 10uF | A → VCC, C → GND | Recorded association with IC1 at VCC on VCC | [B1](../../../functional_block_controller_microcontroller_attiny85/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
