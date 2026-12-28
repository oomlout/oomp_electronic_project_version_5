<!-- block-examples:start -->
# Realtime · RTC_PCF8523/T · Example 3

[functional_block_clock_realtime_pcf8523](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_45a2c8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pi Cowbell Adalogger · 45a2c8](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_adalogger_pcb_adafruit_pi_cowbell_adalogger_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B1) | layout_001 | IC1, Q1, R3, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 45a2c8 B1">](circuit.svg)

Diagram from 45a2c8 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 45a2c8 | IC1 · VDD | Local bypass · C1 10uF · Net-(IC1-VDD) to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45a2c8&block=B1) |

## Components

RTC_PCF8523/T, 32.768, [electronic_resistor_0603_1000_ohm](https://oom.lt/electronic_resistor_0603_1000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [45a2c8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pi_cowbell_adalogger_pcb_adafruit_pi_cowbell_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_realtime_pcf8523_adafruit_adaf_45a2c8`
<!-- block-examples:end -->
