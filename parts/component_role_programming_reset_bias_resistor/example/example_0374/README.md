<!-- atlas-category:start -->
# Reset bias resistor · LoRa-Bee_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0374 · 44a427

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/README.md) · [Board pattern](../../../board_pattern_radio_lora/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_lo_ra_bee_lo_ra_bee_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 100k | 1 → RST, 2 → +3V3 | Reset connected to +3V3 | [B1](../../../functional_block_radio_transceiver/example/example_0004/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
