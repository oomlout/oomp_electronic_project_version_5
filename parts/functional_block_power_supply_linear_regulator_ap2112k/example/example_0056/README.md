<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 56

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c2218f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro M4 Express Air Lift · c2218f](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c2218f&block=B7) | layout_001 | U2, C6, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c2218f B7">](circuit.svg)

Diagram from c2218f · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c2218f | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c2218f&block=B7) |
| c2218f | U2 · OUT | Output bypass · C6 .1u · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c2218f&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c2218f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_c2218f`
<!-- block-examples:end -->
