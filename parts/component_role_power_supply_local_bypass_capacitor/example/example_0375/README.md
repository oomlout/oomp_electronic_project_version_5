<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0375 · 67fd51

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_spark_fun_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_module_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_spark_fun_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 47nF | 1 → DVDD, 2 → GND | Recorded association with U1 at DVDD on DVDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |
| C12 | 1.0uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDDA on VDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |
| C13 | 1.0uF | 1 → VDD, 2 → GND | Recorded association with U1 at VCC on VDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |
| C14 | 1.0uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDDA on VDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |
| C15 | 1.0uF | 1 → VDD, 2 → GND | Recorded association with U1 at VCC on VDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |
| C16 | 2.2uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDDA on VDD | [B3](../../../functional_block_controller_microcontroller_apollo3/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
