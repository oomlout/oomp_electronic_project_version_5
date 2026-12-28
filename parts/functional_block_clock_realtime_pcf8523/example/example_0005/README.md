<!-- block-examples:start -->
# Realtime · PCF8523T · Example 5

[functional_block_clock_realtime_pcf8523](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_74b4f3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SMT Datalogger Shield Rev C · 74b4f3](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B1) | layout_001 | IC1, Y1, B1, R8, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 74b4f3 B1">](circuit.svg)

Diagram from 74b4f3 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 74b4f3 | IC1 · VDD | Local bypass · C1 10uF · Net-(IC1-VDD) to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B1) |

## Components

PCF8523T, 32.768kHz, CR1220, [electronic_resistor_0805_10000_ohm](https://oom.lt/electronic_resistor_0805_10000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [74b4f3 analysis](../../../../parts/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_realtime_pcf8523_adafruit_adaf_74b4f3`
<!-- block-examples:end -->
