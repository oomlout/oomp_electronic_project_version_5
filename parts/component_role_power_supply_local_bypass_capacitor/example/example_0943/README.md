<!-- atlas-category:start -->
# Local bypass capacitor · MI0283QT_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0943 · 61900a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/README.md) · [Board pattern](../../../board_pattern_display_tft/example/example_0045/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_mi0283_qt_adapter_mi0283_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 100nF | 1 → +3V3, 2 → GND | Recorded association with IC1 at VCC on +3V3 | [B2](../../../functional_block_interface_touch/example/example_0002/README.md) |
| C6 | 100nF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VCC on +3V3 | [B3](../../../functional_block_interface_buffer/example/example_0001/README.md) |
| C7 | 100nF | 1 → +3V3, 2 → GND | Recorded association with IC2 at VCC on +3V3 | [B3](../../../functional_block_interface_buffer/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
