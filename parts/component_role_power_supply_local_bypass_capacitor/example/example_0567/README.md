<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Py Portal Pynt

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0567 · 9c8c5a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | .1u | 1 → GND, 2 → 3.3V | Inferred association with IC1 at VCC on 3.3V | [B39](../../../functional_block_logic_buffer/example/example_0016/README.md) |
| C21 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VCC on 3.3V | [B28](../../../functional_block_communication_radio/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
