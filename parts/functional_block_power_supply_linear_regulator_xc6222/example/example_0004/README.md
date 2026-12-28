<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 4

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1e04fb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Stereo Audio Codec Breakout WM8960 · 1e04fb](../../../oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e04fb&block=B11) | layout_001 | U3, C1, C31 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1e04fb B11">](circuit.svg)

Diagram from 1e04fb · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1e04fb | U3 · IN | Input bypass · C1 0.1uF · VIN to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e04fb&block=B11) |
| 1e04fb | U3 · IN | Input bypass · C31 10uF · VIN to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e04fb&block=B11) |

## Components

XC6222B331MR-G, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [1e04fb analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_audio_codec_breakout_wm8960_stereo_audio_codec_breakout_wm8960_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_1e04fb`
<!-- block-examples:end -->
