<!-- block-examples:start -->
# Linear regulator · 3.3V/150mA · Example 11

[functional_block_power_supply_linear_regulator_mic520533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_da55cc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Lo Ra Serial 433 MHz 1 W · da55cc](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_433_mhz_1_w_current/README.md#inside-the-board) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) | layout_001 | U3, C4, C3, C5, C7, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on da55cc B14">](circuit.svg)

Diagram from da55cc · B14. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| da55cc | U3 · IN | Input bypass · C5 1.0uF · 5V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) |
| da55cc | U3 · IN | Input bypass · C7 10uF · 5V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) |
| da55cc | U3 · IN | Input bypass · C8 47uF · 5V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) |
| da55cc | U3 · OUT | Output bypass · C3 1.0uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) |
| da55cc | U3 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da55cc&block=B14) |

## Components

3.3V/150mA, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF, 47uF

First listed board · [da55cc analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_433_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic520533_sparkfun_spar_da55cc`
<!-- block-examples:end -->
