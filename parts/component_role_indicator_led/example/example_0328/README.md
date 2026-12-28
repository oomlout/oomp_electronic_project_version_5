<!-- atlas-category:start -->
# Indicator LED · simple CH552 type A

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0328 · 5c3298

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_type_a_current/README.md) · [Board pattern](../../../board_pattern_controller_usb/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_type_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | PWR | A → N$3, K → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0108/README.md) |
| LED2 | P3.3 | A → N$2, K → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0034/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
