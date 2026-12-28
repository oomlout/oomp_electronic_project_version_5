<!-- atlas-category:start -->
# Reset switch · RP2040 Mikro BUS

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0203 · a476ca

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_rp2040_mikro_bus_dev_board_rp2040_mikro_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | 1 → GND, 3 → !RESET! | Switch connects reset to GND | [B36](../../../functional_block_input_switch/example/example_0633/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
