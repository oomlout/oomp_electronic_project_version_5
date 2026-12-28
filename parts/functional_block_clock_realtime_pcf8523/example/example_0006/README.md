<!-- block-examples:start -->
# Realtime · RTC_PCF8523T · Example 6

[functional_block_clock_realtime_pcf8523](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_9af218

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafrruit PCF8523 QT · 9af218](../../../oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9af218&block=B3) | layout_001 | IC1, C5, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9af218 B3">](circuit.svg)

Diagram from 9af218 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9af218 | IC1 · VDD | Local bypass · C1 10uF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9af218&block=B3) |
| 9af218 | IC1 · VDD | Local bypass · C4 10uF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9af218&block=B3) |
| 9af218 | IC1 · VDD | Local bypass · C5 0.1uF · VDD to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9af218&block=B3) |

## Components

RTC_PCF8523T, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [9af218 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafrruit_pcf8523_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_realtime_pcf8523_adafruit_adaf_9af218`
<!-- block-examples:end -->
