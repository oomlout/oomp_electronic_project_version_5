<!-- pattern-examples:start -->
# Adafruit UDA1334 I2 S DAC · example_0024

[board_pattern_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9)

[<img src="../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/oomp_normalized/presentation/module_square.svg" width="540" alt="702cc9 modules">](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/README.md#inside-the-board)

Source · adafruit · 702cc9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [DAC](../../../../navigation/functional_block/audio/dac/README.md) | U1 · UDA1334ATS<br>Local bypass C1 · Local bypass C2 · Local bypass C3 · Local bypass C4 | [B1](../../../functional_block_audio_dac/example/example_0004/README.md) |
| [Filter](../../../../navigation/functional_block/audio/filter/README.md) | 2 × 47uF | [B2](../../../functional_block_audio_filter/example/example_0005/README.md), [B3](../../../functional_block_audio_filter/example/example_0006/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | R7 · 10k | [B4](../../../functional_block_configuration_mode/example/example_0015/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C11 · Output bypass C12 | [B5](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0003/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | X2 · 19269 | [B6](../../../functional_block_connector_audio/example/example_0010/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0550/README.md) |
| [I²S header](../../../../navigation/functional_block/connector/i2s/header/2_54_mm/README.md) | JP3 · 9 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0551/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × Ferrite | [B9](../../../functional_block_power_supply_ferrite/example/example_0041/README.md), [B10](../../../functional_block_power_supply_ferrite/example/example_0042/README.md) |
<!-- pattern-examples:end -->
