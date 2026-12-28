<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 41

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_94dc81

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit p IRkeyboard · 94dc81](../../../oomp_project_github_adafruit_adafruit_p_irkey_pcb_adafruit_p_irkeyboard_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B3) | [layout_001](layout_001/README.md) | U1, C3, C8 | proposed |
| [Adafruit Neo Trinkey · b20c55](../../../oomp_project_github_adafruit_adafruit_neo_trinkey_pcb_adafruit_neo_trinkey_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b20c55&block=B3) | [layout_002](layout_002/README.md) | U1, C3, C8 | proposed |
| [Adafruit Rotary Trinkey · 8499d8](../../../oomp_project_github_adafruit_adafruit_rotary_trinkey_pcb_adafruit_rotary_trinkey_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8499d8&block=B2) | [layout_003](layout_003/README.md) | U1, C3, C8 | proposed |
| [Adafruit Slider Trinkey · 997a33](../../../oomp_project_github_adafruit_adafruit_slider_trinkey_pcb_adafruit_slider_trinkey_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=997a33&block=B3) | [layout_004](layout_004/README.md) | U1, C3, C8 | proposed |
| [Adafruit Neo Key Trinkey · fd40db](../../../oomp_project_github_adafruit_adafruit_neo_key_trinkey_pcb_adafruit_neo_key_trinkey_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd40db&block=B2) | [layout_005](layout_005/README.md) | U1, C3, C8 | proposed |
| [Adafruit Proximity Trinkey · abd199](../../../oomp_project_github_adafruit_adafruit_proximity_trinkey_pcb_adafruit_proximity_trinkey_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B4) | [layout_006](layout_006/README.md) | U1, C3, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 94dc81 B3">](circuit.svg)

Diagram from 94dc81 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 94dc81 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B3) |
| 94dc81 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94dc81&block=B3) |
| b20c55 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b20c55&block=B3) |
| b20c55 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b20c55&block=B3) |
| 8499d8 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8499d8&block=B2) |
| 8499d8 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8499d8&block=B2) |
| 997a33 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=997a33&block=B3) |
| 997a33 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=997a33&block=B3) |
| fd40db | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd40db&block=B2) |
| fd40db | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd40db&block=B2) |
| abd199 | U1 · IN | Input bypass · C3 10uF · VBUS to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B4) |
| abd199 | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abd199&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [94dc81 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_p_irkey_pcb_adafruit_p_irkeyboard_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_94dc81`
<!-- block-examples:end -->
