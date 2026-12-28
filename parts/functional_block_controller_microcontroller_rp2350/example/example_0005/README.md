<!-- block-examples:start -->
# Microcontroller · RP2350A · Example 5

[functional_block_controller_microcontroller_rp2350](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b96645

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Thing Plus - RP2350 (Ding and Dent) · b96645](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B10) | layout_001 | U1, C12, C15, C17, C18, C19, C7, C8, C9, C20 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b96645 B10">](circuit.svg)

Diagram from b96645 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b96645 | U1 · DVDD | Local bypass · C18 0.1uF · 1.1V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B10) |
| b96645 | U1 · DVDD | Local bypass · C19 0.1uF · 1.1V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B10) |
| b96645 | U1 · DVDD | Local bypass · C20 10uF · 1.1V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B10) |
| b96645 | U1 · DVDD | Local bypass · C7 0.1uF · 1.1V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B10) |

## Components

RP2350A, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [b96645 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2350_sparkfun_spar_b96645`
<!-- block-examples:end -->
