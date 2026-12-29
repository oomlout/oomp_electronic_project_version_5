<!-- atlas-category:start -->
# Reset bias resistor · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0372 · 2579e6

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R32 | R_10k_0402 | 1 → GND, 2 → /Main Power Stage/PDC_RESET | Reset connected to GND | [B7](../../../functional_block_communication_usb_power_delivery/example/example_0001/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
