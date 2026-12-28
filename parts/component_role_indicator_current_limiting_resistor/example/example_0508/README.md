<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit 50pin to 40pin TFT with AR1100 Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0508 · 9d2db0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/README.md) · [Board pattern](../../../board_pattern_display_adapter_parallel/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_pcb_adafruit_50pin_to_40pin_tft_with_ar1100_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → GND, 2 → Net-(LED1-PadC) | Only LED1 and R3 share Net-(LED1-PadC) | [B2](../../../functional_block_indicator_status_power/example/example_0077/README.md) |
| R2 | 1K | 1 → GND, 2 → Net-(LED2-PadC) | Only LED2 and R2 share Net-(LED2-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0223/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
