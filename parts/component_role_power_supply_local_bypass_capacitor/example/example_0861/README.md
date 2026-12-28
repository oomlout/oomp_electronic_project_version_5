<!-- atlas-category:start -->
# Local bypass capacitor · Tapestry

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0861 · f1cf7e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0049/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 0.1uF | 1 → 3.3V_A, 2 → GND | Inferred association with U2 at AVDD2 on 3.3V_A | [B1](../../../functional_block_audio_codec_ak4618/example/example_0002/README.md) |
| C18 | 0.1uF | 1 → 3.3V_A, 2 → GND | Inferred association with U2 at AVDD1 on 3.3V_A | [B1](../../../functional_block_audio_codec_ak4618/example/example_0002/README.md) |
| C19 | 1.0uF | 1 → 3.3V_A, 2 → GND | Inferred association with U2 at AVDD1 on 3.3V_A | [B1](../../../functional_block_audio_codec_ak4618/example/example_0002/README.md) |
| C43 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0002/README.md) |
| C44 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0002/README.md) |
| C45 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
