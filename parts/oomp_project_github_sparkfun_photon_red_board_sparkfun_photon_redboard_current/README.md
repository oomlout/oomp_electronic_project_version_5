# Hardware/sparkfun-photon-redboard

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

OOMP matched **23 of 33 eligible references (69.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C6, C8, C9, C12 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7, C10, C11 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_1206_blue`](https://oom.lt/electronic_led_1206_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10 | 2 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | USB | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| JP2 | POWER | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP5 | ARDUINO_R3_NOISPLOCKING | ARDUINO_R3_NOISP_LOCKING | No supported OOMP component family could be inferred. |
| LED3 | RGB LED | PLCC-6-LED | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | MODE | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | WM-N-BM-14 | WM-N-BM-14 | No supported OOMP component family could be inferred. |
| U2 | V_REG_LM1117SOT223 | SOT223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_RedBoard)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wifi](../../navigation/board_pattern/mcu_breakout/wifi/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wifi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="sparkfun photon redboard modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Test](#test-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/programming/reset/sparkfun/spar_fe0019/README.md) | S1 RESET (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/programming/boot/sparkfun/spar_fe0019/README.md) | S2 MODE (unmatched) |
| [B27 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/programming/debug_port/sparkfun/spar_fe0019/README.md) | JP6 DNP (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 3.3V supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm1117](../../navigation/functional_block/power_supply/linear_regulator/lm1117/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/power_supply/linear_regulator/lm1117/sparkfun/spar_fe0019/README.md) | U2 V_REG_LM1117SOT223 (unmatched) · [R7 240](https://oom.lt/electronic_resistor_0603_240_ohm) · [R4 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b20](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b20/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b21/README.md) | [C10 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b21/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b23](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b23/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b21/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b25/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Status LED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_fe0019/README.md) | LED3 RGB LED (unmatched) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R10 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/indicator/activity/sparkfun/spar_fe0019/README.md) | [LED2 BLUE](https://oom.lt/electronic_led_1206_blue) · [R5 300](https://oom.lt/electronic_resistor_0603_300_ohm) · SJ2 D7-LED (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/indicator/status/power/sparkfun/spar_fe0019/README.md) | [LED1 RED](https://oom.lt/electronic_led_1206_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ1 PWR-LED (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · WM-N-BM-14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [wm_n_bm_14](../../navigation/functional_block/controller/module/wm_n_bm_14/README.md) / [sparkfun](../../navigation/functional_block/controller/module/wm_n_bm_14/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/controller/module/wm_n_bm_14/sparkfun/spar_fe0019/README.md) | U1 WM-N-BM-14 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/analog/diode/sparkfun/spar_fe0019/README.md) | D1 MBRA140 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_fe0019/README.md) | [R1 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B9 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/README.md) / [spar_fe0019_b9](../../navigation/functional_block/communication/usb/series_resistor/sparkfun/spar_fe0019_b9/README.md) | [R2 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/connector/contact/sparkfun/spar_fe0019/README.md) | JP5 ARDUINO_R3_NOISPLOCKING (unmatched) |
| [B11 · Spare module pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/connector/header/sparkfun/spar_fe0019/README.md) | JP3 DNP (unmatched) |
| [B12 · Battery access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fe0019_b12](../../navigation/functional_block/connector/header/sparkfun/spar_fe0019_b12/README.md) | JP4 DNP (unmatched) |
| [B13 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/connector/power/sparkfun/spar_fe0019/README.md) | JP2 POWER (unmatched) |
| [B14 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/connector/usb/sparkfun/spar_fe0019/README.md) | JP1 USB (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b29](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b29/README.md) | TP10 TEST-POINTTP_15TH_THRU (unmatched) |
| [B30 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b30](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b30/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B31 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b31](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b31/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B32 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b32](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b32/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b33](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b33/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b34](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b34/README.md) | TP6 TEST-POINTTP_15TH_THRU (unmatched) |
| [B35 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b35](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b35/README.md) | TP7 TEST-POINTTP_15TH_THRU (unmatched) |
| [B36 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b36](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b36/README.md) | TP8 TEST-POINTTP_15TH_THRU (unmatched) |
| [B37 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe0019&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_fe0019_b37](../../navigation/functional_block/test/contact/sparkfun/spar_fe0019_b37/README.md) | TP9 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP5 carries SPI on A3 to A5 and I2C on D0/D1. JP6 repeats JTAG and reset. JP3 takes spare pins. The wireless JTAG test contacts are separate. S2 grounds MODE.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 221 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Spare module pins | SPARE1 through SPARE6 repeat the six corresponding U1 contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Battery access | Access the battery connections · Exposes GND, VBAT |
<!-- catalogue-blocks:end -->
