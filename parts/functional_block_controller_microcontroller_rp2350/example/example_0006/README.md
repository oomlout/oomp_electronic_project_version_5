<!-- block-examples:start -->
# Microcontroller · RP2350B · Example 6

[functional_block_controller_microcontroller_rp2350](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f97338

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun XRP Controller · f97338](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B11) | layout_001 | U1, C10, C11, C3, C4, C5, C6, C7, C8, C12, C16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f97338 B11">](circuit.svg)

Diagram from f97338 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f97338 | U1 · DVDD | Local bypass · C10 0.1uF · 1.1V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B11) |
| f97338 | U1 · DVDD | Local bypass · C11 0.1uF · 1.1V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B11) |
| f97338 | U1 · DVDD | Local bypass · C12 4.7uF · 1.1V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B11) |
| f97338 | U1 · DVDD | Local bypass · C16 4.7uF · 1.1V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B11) |

## Components

RP2350B, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [f97338 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2350_sparkfun_spar_f97338`
<!-- block-examples:end -->
