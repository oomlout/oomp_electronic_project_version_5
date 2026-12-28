<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Pro Micro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0869 · f3ec36

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pro_micro_rp2040_spark_fun_pro_micro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C14 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C15 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C16 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C17 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C21 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C9 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0024/README.md) |
| C23 | 2.2uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B23](../../../functional_block_memory_flash/example/example_0047/README.md) |
| C29 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDD on 3.3V | [B23](../../../functional_block_memory_flash/example/example_0047/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
