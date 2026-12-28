<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 8

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1f2a53_b7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Itsy Bitsy RP2040 · 1f2a53](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1f2a53&block=B7) | layout_001 | U2, C12, C13, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1f2a53 B7">](circuit.svg)

Diagram from 1f2a53 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1f2a53 | U2 · IN | Input bypass · C6 10µF · VHI to GND (inferred, 2.93 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1f2a53&block=B17) |
| 1f2a53 | U2 · OUT | Output bypass · C12 0.1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1f2a53&block=B7) |
| 1f2a53 | U2 · OUT | Output bypass · C13 0.1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1f2a53&block=B7) |
| 1f2a53 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1f2a53&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [1f2a53 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_rp2040_pcb_adafruit_itsy_bitsy_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_1f2a53_b7`
<!-- block-examples:end -->
