<!-- atlas-category:start -->
# Local bypass capacitor · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0951 · dce910

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at DVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C2 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at OVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C3 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at DVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C4 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at OVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C5 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC1 at DVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C6 | 4u7 | 1 → +3V3, 2 → GND | Recorded association with IC1 at OVDD on +3V3 | [B2](../../../functional_block_display_hdmi/example/example_0001/README.md) |
| C11 | 100n | 1 → AVCC, 2 → GND | Recorded association with IC4 at AVCC on AVCC | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| C13 | 100n | 1 → GND, 2 → +5V | Recorded association with IC4 at VCC on +5V | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| C14 | 100n | 1 → GND, 2 → +5V | Recorded association with IC4 at VCC on +5V | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| C15 | 100n | 1 → GND, 2 → +5V | Recorded association with IC4 at VCC on +5V | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
