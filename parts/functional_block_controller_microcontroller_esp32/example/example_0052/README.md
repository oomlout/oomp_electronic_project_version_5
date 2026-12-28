<!-- block-examples:start -->
# Microcontroller · ESP32-PICO-V3-02 · Example 52

[functional_block_controller_microcontroller_esp32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b49130

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun OpenScale - IoT · b49130](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B10) | layout_001 | U6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b49130 B10">](circuit.svg)

Diagram from b49130 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b49130 | U6 · VDD | Local bypass · C10 10uF · 3.3V to GND (inferred, 3.31 mm) | [B57](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B57) |
| b49130 | U6 · VDD | Local bypass · C19 1.0uF · 3.3V to GND (inferred, 1.72 mm) | [B56](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B56) |

## Components

ESP32-PICO-V3-02

First listed board · [b49130 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_esp32_sparkfun_spar_b49130`
<!-- block-examples:end -->
