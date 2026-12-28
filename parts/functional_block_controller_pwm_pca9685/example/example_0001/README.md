<!-- block-examples:start -->
# Pwm · PCA9685 · Example 1

[functional_block_controller_pwm_pca9685](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_171381

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Servo Bonnet · 171381](../../../oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=171381&block=B1) | layout_001 | U2, C1, R4, R5, SJ_A0, SJ_A1, SJ_A2, SJ_A3, SJ_A4, SJ_A5, IO_LEVEL0 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 171381 B1">](circuit.svg)

Diagram from 171381 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 171381 | U2 · VDD | Local bypass · C1 10uF · VDDIO to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=171381&block=B1) |

## Components

PCA9685, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), 10K, 10K, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPERREFLOW_NOPASTE, SOLDERJUMPER_2WAY

First listed board · [171381 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_servo_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_pwm_pca9685_adafruit_adaf_171381`
<!-- block-examples:end -->
