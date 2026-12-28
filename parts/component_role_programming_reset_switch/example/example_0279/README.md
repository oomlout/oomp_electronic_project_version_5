<!-- atlas-category:start -->
# Reset switch · Adafruit Pi Cowbell Camera Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0279 · db9d54

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/README.md) · [Board pattern](../../../board_pattern_host_shield_camera/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW2 | tact | A → ~{RESET}, B → GND, A' → ~{RESET}, B' → GND | Switch connects reset to GND | [B15](../../../functional_block_input_switch/example/example_0364/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
