<!-- atlas-category:start -->
# Reset switch · Adafruit Proximity Trinkey

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0220 · abd199

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q2 | reset | A → ~{RESET}, B → GND, A' → ~{RESET}, B' → GND | Switch connects reset to GND | [B10](../../../functional_block_programming_reset/example/example_0054/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
