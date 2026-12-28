<!-- block-examples:start -->
# Microphone · MIC_I2S_SPH0645 · Example 15

[functional_block_audio_microphone](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_d66589

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit I2 S Mic SPK0415 HM4 H · d66589](../../../oomp_project_github_adafruit_adafruit_i2_s_microphone_breakout_pcb_adafruit_i2_s_mic_spk0415_hm4_h_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66589&block=B1) | layout_001 | IC1, R1, R2, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d66589 B1">](circuit.svg)

Diagram from d66589 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d66589 | IC1 · VDD | Local bypass · C2 220pF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66589&block=B1) |
| d66589 | IC1 · VDD | Local bypass · C4 1uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d66589&block=B1) |

## Components

MIC_I2S_SPH0645, [electronic_resistor_0603_68_ohm](https://oom.lt/electronic_resistor_0603_68_ohm), [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_capacitor_0805_220_pico_farad](https://oom.lt/electronic_capacitor_0805_220_pico_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [d66589 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_i2_s_microphone_breakout_pcb_adafruit_i2_s_mic_spk0415_hm4_h_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_microphone_adafruit_adaf_d66589`
<!-- block-examples:end -->
