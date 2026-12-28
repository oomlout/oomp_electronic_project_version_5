<!-- atlas-category:start -->
# Indicator LED · Adafruit 50pin to 40pin TFT with AR1100 Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0569 · 9d2db0

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/README.md) · [Board pattern](../../../board_pattern_display_adapter_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Green | A → VDD, C → Net-(LED1-PadC) | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_status_power/example/example_0077/README.md) |
| LED2 | red | A → Net-(IC1-LED), C → Net-(LED2-PadC) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0223/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
