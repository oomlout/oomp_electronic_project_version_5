<!-- atlas-category:start -->
# Reset switch · Adafruit AMG8833 Feather Wing

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0224 · af4803

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermal_array/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | SWITCH_TACT_SMT4.6X2.8 | A → GND, B → RESET, A' → GND, B' → RESET | Switch connects reset to GND | [B10](../../../functional_block_programming_reset/example/example_0068/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
