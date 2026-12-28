<!-- atlas-category:start -->
# Reset switch · Arduino Fio

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0132 · 683280

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | TAC_SWITCHSMD | 1 → GND, 2 → GND, 3 → RST, 4 → RST | Switch connects reset to GND | [B2](../../../functional_block_programming_reset/example/example_0154/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
