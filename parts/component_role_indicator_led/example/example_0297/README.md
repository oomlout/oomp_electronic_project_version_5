<!-- atlas-category:start -->
# Indicator LED · Adafruit Ultimate GPS USB C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0297 · 53b5b4

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/README.md) · [Board pattern](../../../board_pattern_gnss_usb/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D3 | YELLOW | A → Net-(D3-PadA), C → Net-(U3A-GPIO0/TXLED) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0126/README.md) |
| D4 | YELLOW | A → Net-(D4-PadA), C → Net-(U3A-GPIO1/RXLED) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0127/README.md) |
| LED1 | RED | A → FIX, C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0125/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
