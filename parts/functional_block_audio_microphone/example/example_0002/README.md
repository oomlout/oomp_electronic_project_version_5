<!-- block-examples:start -->
# Microphone · ICS-43434 · Example 2

[functional_block_audio_microphone](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2a57cf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit I2 S MEMS Microphone Breakout ICS 43434 · 2a57cf](../../../oomp_project_github_adafruit_adafruit_i2_s_mems_microphone_breakout_pcb_adafruit_i2_s_mems_microphone_breakout_ics_43434_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a57cf&block=B1) | layout_001 | IC1, R1, R2, R3, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2a57cf B1">](circuit.svg)

Diagram from 2a57cf · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2a57cf | IC1 · VDD | Local bypass · C2 0.1uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a57cf&block=B1) |
| 2a57cf | IC1 · VDD | Local bypass · C4 1uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a57cf&block=B1) |

## Components

ICS-43434, [electronic_resistor_0603_68_ohm](https://oom.lt/electronic_resistor_0603_68_ohm), [electronic_resistor_0603_47000_ohm](https://oom.lt/electronic_resistor_0603_47000_ohm), [electronic_resistor_0603_47000_ohm](https://oom.lt/electronic_resistor_0603_47000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [2a57cf analysis](../../../../parts/oomp_project_github_adafruit_adafruit_i2_s_mems_microphone_breakout_pcb_adafruit_i2_s_mems_microphone_breakout_ics_43434_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_microphone_adafruit_adaf_2a57cf`
<!-- block-examples:end -->
