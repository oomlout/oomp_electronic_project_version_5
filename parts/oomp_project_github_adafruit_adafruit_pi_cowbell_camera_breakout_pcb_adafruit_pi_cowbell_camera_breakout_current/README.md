# Adafruit PiCowbell Camera Breakout

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **21 of 29 eligible references (72.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 109 other references. The PCB contains 95 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10, C11, C12, C13, C14 | 8 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C8 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| OSC1 | 16MHz 3.3V Oscillator | OSC_3.2X2.5MM | No supported OOMP component family could be inferred. |
| SW1 | SPST_RA | SPST_TACTILE_RA_2_4_3.5MM | No supported OOMP component family could be inferred. |
| SW2 | tact | BTN_RKB2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | TLV74315 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | TLV74328 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MOLEX_104031-0811 | No supported OOMP component family could be inferred. |
| X2 | CAMERA_OV2640_SLIM | OV2640FSL_SLIM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiCowbell-Camera-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_cowbell_camera_breakout_pcb_adafruit_pi_cowbell_camera_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [camera](../../navigation/board_pattern/host_shield/camera/README.md) / [adafruit](../../navigation/board_pattern/host_shield/camera/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi Cowbell Camera Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Programming](#programming-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Camera clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [source_select](../../navigation/functional_block/clock/source_select/README.md) / [adafruit](../../navigation/functional_block/clock/source_select/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/clock/source_select/adafruit/adaf_db9d54/README.md) | OSC1 16MHz 3.3V Oscillator (unmatched) · SJ2 SOLDERJUMPER_2WAY (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Camera reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_db9d54/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_db9d54/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B12 · Camera](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [camera](../../navigation/functional_block/connector/camera/README.md) / [adafruit](../../navigation/functional_block/connector/camera/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/camera/adafruit/adaf_db9d54/README.md) | X2 CAMERA_OV2640_SLIM (unmatched) |
| [B13 · Pico](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pico](../../navigation/functional_block/connector/pico/README.md) / [adafruit](../../navigation/functional_block/connector/pico/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/connector/pico/adafruit/adaf_db9d54/README.md) | CB1 PICOWBELL_THM (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_db9d54/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · TLV74315](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [vregsot23](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/adafruit/adaf_db9d54/README.md) | U1 TLV74315 (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B6 · TLV74328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [vregsot23](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/adafruit/README.md) / [adaf_db9d54_b6](../../navigation/functional_block/power_supply/linear_regulator/vregsot23/adafruit/adaf_db9d54_b6/README.md) | U2 TLV74328 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C10 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_db9d54/README.md) | [FB1 ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/analog/capacitor/adafruit/adaf_db9d54/README.md) | [C7 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_db9d54/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_db9d54_b9](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_db9d54_b9/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [adafruit](../../navigation/functional_block/configuration/signal_link/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/configuration/signal_link/adafruit/adaf_db9d54/README.md) | SJ3 SOLDERJUMPERCLOSED (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/configuration/strap/adafruit/adaf_db9d54/README.md) | SJ1 SOLDERJUMPER (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/input/switch/adafruit/adaf_db9d54/README.md) | SW1 SPST_RA (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_db9d54_b15](../../navigation/functional_block/input/switch/adafruit/adaf_db9d54_b15/README.md) | SW2 tact (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/memory/removable/adafruit/adaf_db9d54/README.md) | X1 MICROSD (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db9d54&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_db9d54](../../navigation/functional_block/test/contact/adafruit/adaf_db9d54/README.md) | TP1 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 selects XCLK from OSC1 or AD0. X2 sends PCLK and DATA2 through DATA9 to CB1. X1 uses separate SPI and CARD_CS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 156 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- FB1 — Ferrite value does not establish 600 ohm impedance or 500 mA current rating.
<!-- catalogue-blocks:end -->
