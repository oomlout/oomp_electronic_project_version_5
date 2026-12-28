<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 15

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7c4382

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TS3 USB30 USB 1 to 2 Switch · 7c4382](../../../oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382&block=B2) | layout_001 | U2, C7, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7c4382 B2">](circuit.svg)

Diagram from 7c4382 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7c4382 | U2 · IN | Input bypass · C3 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382&block=B2) |
| 7c4382 | U2 · IN | Input bypass · C4 10uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382&block=B2) |
| 7c4382 | U2 · IN | Input bypass · C7 0.1uF · VBUS to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382&block=B2) |
| 7c4382 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND (inferred, 2.39 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c4382&block=B14) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7c4382 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ts3_usb30_pcb_adafruit_ts3_usb30_usb_1_to_2_switch_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_7c4382`
<!-- block-examples:end -->
