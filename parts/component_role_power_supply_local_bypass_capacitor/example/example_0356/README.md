<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit CLUE n RF52840 Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0356 · 60de65

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/README.md) · [Board pattern](../../../board_pattern_controller_multisensor/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with IC3 at VDDIO on 3.3V | [B9](../../../functional_block_sensor_motion_lis3mdl/example/example_0003/README.md) |
| C13 | 10uF | 1 → GND, 2 → 3.3V | Inferred association with IC2 at VCC on 3.3V | [B39](../../../functional_block_memory_flash/example/example_0017/README.md) |
| C4 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with IC2 at VCC on 3.3V | [B39](../../../functional_block_memory_flash/example/example_0017/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
