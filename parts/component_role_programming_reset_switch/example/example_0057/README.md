<!-- atlas-category:start -->
# Reset switch · Adafruit QT2040 Trinkey

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0057 · 2b7d51

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW2 | SWITCH_SPST_TACT_RA | 1 → GND, 2 → ~{RESET} | Switch connects reset to GND | [B13](../../../functional_block_programming_reset/example/example_0016/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
