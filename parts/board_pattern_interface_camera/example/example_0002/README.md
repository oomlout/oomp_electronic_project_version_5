<!-- pattern-examples:start -->
# reCamera S101 OV5647 v1.1 · example_0002

[board_pattern_interface_camera](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0151a1)

[<img src="../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0151a1 modules">](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/README.md#inside-the-board)

Source · seeed · 0151a1 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_seeed_studio_oshw_re_camera_series_re_camera_s101_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Host interface](../../../../navigation/functional_block/connector/board_to_board/README.md) | J1 · ST-BTB-058060-B | [B1](../../../functional_block_connector_board_to_board/example/example_0003/README.md) |
| [Camera interface](../../../../navigation/functional_block/connector/camera/README.md) | J2 · DF30FC-24DS-0.4V | [B2](../../../functional_block_connector_camera/example/example_0007/README.md) |
| [Camera 2.8 V](../../../../navigation/functional_block/power_supply/linear_regulator/2_8_volt/sgm2036/README.md) | U1 · SGM2036S-2.8XXDH4G/TR<br>Input bypass C5 · Output bypass C11 · Output bypass C6 | [B3](../../../functional_block_power_supply_linear_regulator_2_8_volt_sgm2036/example/example_0001/README.md) |
| [Camera 1.5 V](../../../../navigation/functional_block/power_supply/linear_regulator/1_5_volt/sgm2036/README.md) | U2 · SGM2036S-1.5XXDH4G/TR<br>Input bypass C12 · Output bypass C13 · Output bypass C14 | [B4](../../../functional_block_power_supply_linear_regulator_1_5_volt_sgm2036/example/example_0001/README.md) |
| [Camera 1.8 V](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q3 · CJ2101 | [B5](../../../functional_block_power_supply_load_switch/example/example_0034/README.md) |
| [Camera clock](../../../../navigation/functional_block/clock/oscillator/README.md) | X1 · 24MHz | [B6](../../../functional_block_clock_oscillator/example/example_0010/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | MIC1 · B4013AM422-42 | [B7](../../../functional_block_audio_microphone/example/example_0036/README.md) |
| [Speaker output](../../../../navigation/functional_block/audio/amplifier/README.md) | U3 · NS4150B<br>Local bypass C20 · Local bypass C21 · Local bypass C22 | [B8](../../../functional_block_audio_amplifier/example/example_0056/README.md) |
| [White illumination](../../../../navigation/functional_block/lighting/led/white/README.md) | Q1 · YJL2102W | [B9](../../../functional_block_lighting_led_white/example/example_0001/README.md) |
| [Status lights](../../../../navigation/functional_block/indicator/status/README.md) | D5 · Green | [B10](../../../functional_block_indicator_status/example/example_0429/README.md) |
| [Test points](../../../../navigation/functional_block/test/contact/README.md) | TP1 · Test Point | [B11](../../../functional_block_test_contact/example/example_1245/README.md) |
| [Isolated contacts](../../../../navigation/functional_block/connector/contact/README.md) | M1 · PTH_5X2MM | [B12](../../../functional_block_connector_contact/example/example_0458/README.md) |
<!-- pattern-examples:end -->
