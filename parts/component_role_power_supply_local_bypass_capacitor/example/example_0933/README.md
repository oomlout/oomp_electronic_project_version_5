<!-- atlas-category:start -->
# Local bypass capacitor · reCamera S401 GC2053

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0933 · 5abe94

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_2002_s4_gc2053_sensor_board_sch_pcb_250905_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_2002_s4_gc2053_sensor_board_sch_pcb_250905_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 10uF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0057/README.md) |
| C21 | 100nF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0057/README.md) |
| C22 | 1uF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0057/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
