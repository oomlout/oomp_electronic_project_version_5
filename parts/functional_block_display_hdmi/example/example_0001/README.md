<!-- block-examples:start -->
# TFP401A receiver · TFP401A-PAD · Example 1

[functional_block_display_hdmi](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_dce910

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [HDMI-Display_v11 · dce910](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) | layout_002 | IC1, R5, R6, R7, R8, R9, R10, OCK0, STAG0, PIXS0, ST0, C1, C2, C3, C4, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dce910 B2">](circuit.svg)

Diagram from dce910 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dce910 | IC1 · DVDD | Local bypass · C1 100n · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |
| dce910 | IC1 · OVDD | Local bypass · C2 100n · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |
| dce910 | IC1 · DVDD | Local bypass · C3 100n · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |
| dce910 | IC1 · OVDD | Local bypass · C4 100n · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |
| dce910 | IC1 · DVDD | Local bypass · C5 4u7 · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |
| dce910 | IC1 · OVDD | Local bypass · C6 4u7 · +3V3 to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B2) |

## Components

TFP401A-PAD, [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_1000_ohm](https://oom.lt/electronic_resistor_0402_1000_ohm), [electronic_resistor_0402_22_ohm](https://oom.lt/electronic_resistor_0402_22_ohm), JUMPER2-0201-NC, JUMPER2-0201-NC, JUMPER2-0201-NC, JUMPER2-0201-NC, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [dce910 analysis](../../../../parts/oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_display_hdmi_watterott_watt_dce910`
<!-- block-examples:end -->
