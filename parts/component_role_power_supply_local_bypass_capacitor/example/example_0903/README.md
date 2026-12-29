<!-- atlas-category:start -->
# Local bypass capacitor · pt1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0903 · fad230

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_electrolama_pt1_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_hub/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 100n | 1 → GND, 2 → VUSB | Inferred association with IC2 at VDD5 on VUSB | [B10](../../../functional_block_communication_usb_hub_sl2_1a/example/example_0001/README.md) |
| C6 | 100n | 1 → GND, 2 → VUSB | Inferred association with IC3 at VCC on VUSB | [B1](../../../functional_block_logic_enable/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
