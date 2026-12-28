<!-- atlas-category:start -->
# Local bypass capacitor · Base Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0923 · ff5855

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → GND, 2 → 1.8V | Inferred association with U2 at VCCIO on 1.8V | [B2](../../../functional_block_communication_usb_uart/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
