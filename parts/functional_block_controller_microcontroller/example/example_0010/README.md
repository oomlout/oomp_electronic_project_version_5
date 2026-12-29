<!-- block-examples:start -->
# ATmega32U4 · ATMEGA32U4-MU · Example 10

[functional_block_controller_microcontroller](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_dce910

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [HDMI-Display_v11 · dce910](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B6) | layout_001 | IC4, C10, C11, C12, C13, C14, C15, Q1, R12, R15, L2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dce910 B6">](circuit.svg)

Diagram from dce910 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dce910 | IC4 · AVCC | Local bypass · C11 100n · AVCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B6) |
| dce910 | IC4 · VCC | Local bypass · C13 100n · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B6) |
| dce910 | IC4 · VCC | Local bypass · C14 100n · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B6) |
| dce910 | IC4 · VCC | Local bypass · C15 100n · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dce910&block=B6) |

## Components

ATMEGA32U4-MU, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), 16MHz, [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), INDUCTOR-0603

First listed board · [dce910 analysis](../../../../parts/oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_watterott_watt_dce910`
<!-- block-examples:end -->
