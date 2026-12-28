<!-- atlas-category:start -->
# Indicator LED · simple CH552 shell

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0808 · dd6d01

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_shell_current/README.md) · [Board pattern](../../../board_pattern_controller_usb/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_simple_ch552_shell_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | PWR | A → Net-(LED1-PadA), K → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0069/README.md) |
| LED2 | P3.3 | A → Net-(LED2-PadA), K → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0209/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
