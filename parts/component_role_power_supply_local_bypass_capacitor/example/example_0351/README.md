<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Crickit HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0351 · 5fda2a

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 10uF | 1 → VDD, 2 → GND | Inferred association with IC1 at VDDIO on VDD | [B5](../../../functional_block_controller_microcontroller_atsamd21g/example/example_0001/README.md) |
| C24 | 10uF | 1 → 5.0V, 2 → GND | Inferred association with U3 at VDD on 5.0V | [B31](../../../functional_block_audio_amplifier/example/example_0013/README.md) |
| C1 | 10µF | 1 → 5.0V, 2 → GND | Inferred association with IC3 at VCC on 5.0V | [B49](../../../functional_block_logic_buffer/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
