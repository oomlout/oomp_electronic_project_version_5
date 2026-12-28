<!-- atlas-category:start -->
# Indicator LED · ch55x Reboot Tool

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0223 · 3cfcf5

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_ch55x_reboot_tool_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | PWR | A → N$3, K → GND | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0029/README.md) |
| LED2 | P3.3 | A → N$2, K → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0034/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
