<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Stepoko

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0820 · fcf525

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/README.md) · [Board pattern](../../../board_pattern_controller_cnc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R18 | 1K | 1 → Net-(D1-PadA), 2 → 5V | Only D1 and R18 share Net-(D1-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0987/README.md) |
| R41 | 1K | 1 → Net-(D10-PadA), 2 → D10-LIM-Y | Only D10 and R41 share Net-(D10-PadA) | [B14](../../../functional_block_indicator_activity/example/example_0979/README.md) |
| R44 | 1K | 1 → Net-(D11-PadA), 2 → 5V | Only D11 and R44 share Net-(D11-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0974/README.md) |
| R47 | 1K | 1 → Net-(D12-PadA), 2 → D4-STEP-Z | Only D12 and R47 share Net-(D12-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0982/README.md) |
| R46 | 1K | 1 → Net-(D13-PadA), 2 → D7-DIR-Z | Only D13 and R46 share Net-(D13-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0988/README.md) |
| R45 | 1K | 1 → Net-(D14-PadA), 2 → MISO-D12-LIMIT-Z | Only D14 and R45 share Net-(D14-PadA) | [B15](../../../functional_block_indicator_activity/example/example_0980/README.md) |
| R49 | 1K | 1 → Net-(D15-PadA), 2 → STEP-EN_LED | Only D15 and R49 share Net-(D15-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0983/README.md) |
| R56 | 10K | 1 → VIN, 2 → Net-(D18-PadA) | Only D18 and R56 share Net-(D18-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0369/README.md) |
| R9 | 1K | 1 → Net-(D2-PadA), 2 → 5V | Only D2 and R9 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0984/README.md) |
| R51 | 10K | 1 → VIN, 2 → Net-(D3-PadC) | Only D3 and R51 share Net-(D3-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0975/README.md) |
| R39 | 1K | 1 → Net-(D4-PadA), 2 → D2-STEP-X | Only D4 and R39 share Net-(D4-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0985/README.md) |
| R32 | 1K | 1 → Net-(D5-PadA), 2 → D5-DIR-X | Only D5 and R32 share Net-(D5-PadA) | [B11](../../../functional_block_indicator_activity/example/example_0976/README.md) |
| R31 | 1K | 1 → Net-(D6-PadA), 2 → D9-LIM-X | Only D6 and R31 share Net-(D6-PadA) | [B16](../../../functional_block_indicator_activity/example/example_0981/README.md) |
| R40 | 1K | 1 → Net-(D7-PadA), 2 → ESTOP-LOGIC | Only D7 and R40 share Net-(D7-PadA) | [B12](../../../functional_block_indicator_activity/example/example_0977/README.md) |
| R43 | 1K | 1 → Net-(D8-PadA), 2 → D3-STEP-Y | Only D8 and R43 share Net-(D8-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0986/README.md) |
| R42 | 1K | 1 → Net-(D9-PadA), 2 → D6-DIR-Y | Only D9 and R42 share Net-(D9-PadA) | [B13](../../../functional_block_indicator_activity/example/example_0978/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
