<!-- block-examples:start -->
# DAC · TLV320DAC3100 · Example 5

[functional_block_audio_dac](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_d9dc20

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TLV320 DAC3100 I2 S DAC · d9dc20](../../../oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B1) | layout_001 | U1, C1, C2, R1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d9dc20 B1">](circuit.svg)

Diagram from d9dc20 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d9dc20 | U1 · DVDD | Local bypass · C16 0.1uF · 1.8V to AGND (inferred, 2.04 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B10) |
| d9dc20 | U1 · AVDD | Local bypass · C22 10uF · 3.3V to AGND (inferred, 2.51 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9dc20&block=B14) |

## Components

TLV320DAC3100, 100uF/6.3V, 100uF/6.3V, [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm)

First listed board · [d9dc20 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tlv320_dac3100_i2_s_dac_pcb_adafruit_tlv320_dac3100_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_dac_adafruit_adaf_d9dc20`
<!-- block-examples:end -->
