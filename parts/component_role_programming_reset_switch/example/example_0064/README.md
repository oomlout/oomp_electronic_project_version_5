<!-- atlas-category:start -->
# Reset switch · Adafruit SHT4x Trinkey

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0064 · 31c2ca

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sht4x_trinkey_pcb_adafruit_sht4x_trinkey_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_humidity/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sht4x_trinkey_pcb_adafruit_sht4x_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RESET0 | RKB | A → ~{RESET}, B → GND, A' → ~{RESET}, B' → GND | Switch connects reset to GND | [B7](../../../functional_block_programming_reset/example/example_0048/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
