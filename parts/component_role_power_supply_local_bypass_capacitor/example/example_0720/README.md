<!-- atlas-category:start -->
# Local bypass capacitor · floppy IDC to SMT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0720 · c5824e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_idc_to_smt_current/README.md) · [Board pattern](../../../board_pattern_interface_floppy/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_floppy_pcb_floppy_idc_to_smt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | CAP_CERAMIC0805-NOOUTLINE | 1 → 5.0V, 2 → GND | Recorded association with U1 at VCC on 5.0V | [B1](../../../functional_block_communication_buffer_74lcx245/example/example_0002/README.md) |
| C1 | CAP_CERAMIC0805-NOOUTLINE | 1 → VDDIO, 2 → GND | Recorded association with U2 at VCC on VDDIO | [B2](../../../functional_block_communication_buffer_74lcx245/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
