<!-- block-examples:start -->
# Realtime · PCF8523T · Example 4

[functional_block_clock_realtime_pcf8523](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4f0b62

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [adalogger featherwing · 4f0b62](../../../oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B1) | layout_001 | IC1, R4, C1, Y1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4f0b62 B1">](circuit.svg)

Diagram from 4f0b62 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4f0b62 | IC1 · VDD | Local bypass · C1 10uF · Net-(IC1-VDD) to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f0b62&block=B1) |

## Components

PCF8523T, [electronic_resistor_0603_1000_ohm](https://oom.lt/electronic_resistor_0603_1000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), 32khz

First listed board · [4f0b62 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_adalogger_feather_wing_pcb_adalogger_featherwing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_realtime_pcf8523_adafruit_adaf_4f0b62`
<!-- block-examples:end -->
