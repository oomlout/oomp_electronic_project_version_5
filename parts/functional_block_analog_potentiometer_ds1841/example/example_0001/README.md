<!-- block-examples:start -->
# Potentiometer · DS1841 · Example 1

[functional_block_analog_potentiometer_ds1841](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_073f53

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [DS1841 · 073f53](../../../oomp_project_github_adafruit_adafruit_ds1841_pcb_ds1841_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073f53&block=B1) | layout_001 | IC1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 073f53 B1">](circuit.svg)

Diagram from 073f53 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 073f53 | IC1 · VCC | Local bypass · C1 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073f53&block=B1) |
| 073f53 | IC1 · VCC | Local bypass · C2 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073f53&block=B1) |

## Components

DS1841, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [073f53 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ds1841_pcb_ds1841_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_potentiometer_ds1841_adafruit_adaf_073f53`
<!-- block-examples:end -->
