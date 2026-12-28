<!-- block-examples:start -->
# Switching converter · PAM2401 · Example 2

[functional_block_power_supply_switching_converter_boost_pam2401](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_733f16

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun MAX30101 Qwiic · 733f16](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1) | layout_001 | U3, L1, R1, R4, C5, C6, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 733f16 B1">](circuit.svg)

Diagram from 733f16 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 733f16 | U3 · VIN | Input bypass · C2 10uF · 3.3V to GND (inferred, 2.56 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B11) |
| 733f16 | U3 · VIN | Input bypass · C5 10uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1) |
| 733f16 | U3 · OUT | Output bypass · C6 22uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1) |
| 733f16 | U3 · OUT | Output bypass · C7 10uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1) |

## Components

PAM2401, 2.2μH, [electronic_resistor_0603_750000_ohm](https://oom.lt/electronic_resistor_0603_750000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [733f16 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_pam2401_sparkfun_spar_733f16`
<!-- block-examples:end -->
