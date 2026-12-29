<!-- atlas-category:start -->
# Reset switch · Adafruit Power Boost Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0207 · a69ce1

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/README.md) · [Board pattern](../../../board_pattern_power_converter_boost/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_shield_pcb_adafruit_power_boost_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | SPST_TACT-KMR2 | 1 → GND, 2 → RESET, 3 → GND, 4 → RESET | Switch connects reset to GND | [B22](../../../functional_block_input_switch/example/example_0274/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
