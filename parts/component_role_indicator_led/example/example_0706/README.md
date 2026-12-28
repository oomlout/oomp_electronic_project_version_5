<!-- atlas-category:start -->
# Indicator LED · Adafruit Circuit Playground Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0706 · c074e0

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D3 | PIN IR | A → GND, C → IR_ANALOGIN | Two-terminal LED in an indicator circuit | [B25](../../../functional_block_indicator_status/example/example_0313/README.md) |
| D5 | IR TX | A → VCC, C → Net-(Q1-C) | Two-terminal LED in an indicator circuit | [B24](../../../functional_block_indicator_status/example/example_0312/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
