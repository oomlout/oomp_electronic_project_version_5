<!-- atlas-category:start -->
# Indicator LED · AVR Pocket Programmer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0363 · 65e460

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Blue | A → Net-(U1-(AIN0/PCI0)PB0), C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0586/README.md) |
| D2 | Red | A → Net-(U1-(OC0B/T1)PD5), C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0587/README.md) |
| D3 | Blue | A → VCC, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0241/README.md) |
| LED1 | Blue | A → D+, C → GND | Two-terminal LED in an indicator circuit | [B13](../../../functional_block_indicator_status/example/example_0391/README.md) |
| LED2 | Blue | A → D-, C → GND | Two-terminal LED in an indicator circuit | [B14](../../../functional_block_indicator_status/example/example_0392/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
