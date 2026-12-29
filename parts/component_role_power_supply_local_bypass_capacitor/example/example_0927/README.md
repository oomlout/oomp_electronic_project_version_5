<!-- atlas-category:start -->
# Local bypass capacitor · reCamera S101 OV5647 v1.1

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0927 · 0151a1

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md) · [Board pattern](../../../board_pattern_interface_camera/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 10uF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0056/README.md) |
| C21 | 100nF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0056/README.md) |
| C22 | 1uF | 1 → Net-(U3-VCC), 2 → GND | Recorded association with U3 at VCC on Net-(U3-VCC) | [B8](../../../functional_block_audio_amplifier/example/example_0056/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
