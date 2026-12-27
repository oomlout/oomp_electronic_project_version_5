# hardware/mini_board/picodvi

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **29 of 36 eligible references (80.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 37 footprints. The last render placed 28 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C7, C11 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4, C5, C6, C8, C9, C13 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12 | 2 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R6 | 3 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R12, R13, R14, R15, R16, R17, R18, R19 | 9 | [`electronic_resistor_0402_270_ohm`](https://oom.lt/electronic_resistor_0402_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB_A | picodvi:USB_A_PLUG_PCB | No supported OOMP component family could be inferred. |
| J5 | NOT_HDMI_A | picodvi:HDMI-SS-53000 | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | picodvi:SW_SPST_PTS815 | No supported OOMP component family could be inferred. |
| U2 | NCP115ASN330 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U3 | W25Q16JV | Package_SON:WSON-8-1EP_6x5mm_P1.27mm_EP3.4x4mm | No supported OOMP component family could be inferred. |
| Y1 | 12 M | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **39 DRC violations** (3 errors and 36 warnings) and **99 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/PicoDVI)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_pico_dvi_mini_board_picodvi_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_controller](../../navigation/board_pattern/display_controller/README.md) / [dvi](../../navigation/board_pattern/display_controller/dvi/README.md) / [adafruit](../../navigation/board_pattern/display_controller/dvi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="picodvi modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Programming](#programming-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Test](#test-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal and loads](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/clock/crystal/adafruit/adaf_caf987/README.md) | Y1 12 M (unmatched) · [C12 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) · [C10 10p](https://oom.lt/electronic_capacitor_0402_10_pico_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/programming/reset/adafruit/adaf_caf987/README.md) | SW1 SW_Push (unmatched) · [R1 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B3 · Flash select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/programming/boot/adafruit/adaf_caf987/README.md) | SW2 SW_Push (unmatched) · [R2 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R3 270](https://oom.lt/electronic_resistor_0402_270_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · DVI output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [dvi](../../navigation/functional_block/communication/dvi/README.md) / [adafruit](../../navigation/functional_block/communication/dvi/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/communication/dvi/adafruit/adaf_caf987/README.md) | J5 NOT_HDMI_A (unmatched) · [R12 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R16 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R13 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R17 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R14 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R18 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R15 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R19 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B8 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series_resistor/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/communication/usb/series_resistor/adafruit/adaf_caf987/README.md) | [R4 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B9 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [adafruit](../../navigation/functional_block/communication/usb/series_resistor/adafruit/README.md) / [adaf_caf987_b9](../../navigation/functional_block/communication/usb/series_resistor/adafruit/adaf_caf987_b9/README.md) | [R5 27R](https://oom.lt/electronic_resistor_0402_27_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/indicator/activity/adafruit/adaf_caf987/README.md) | [D1 LED](https://oom.lt/electronic_led_0805) · [R6 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · RP2040](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/rp2040/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/controller/microcontroller/rp2040/adafruit/adaf_caf987/README.md) | [U1 RP2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) · [C13 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · NCP115ASN330](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ncp115](../../navigation/functional_block/power_supply/linear_regulator/ncp115/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ncp115/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/power_supply/linear_regulator/ncp115/adafruit/adaf_caf987/README.md) | U2 NCP115ASN330 (unmatched) · [C1 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_caf987/README.md) | [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_caf987_b13](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_caf987_b13/README.md) | [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_caf987_b14](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_caf987_b14/README.md) | [C11 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/connector/usb/adafruit/adaf_caf987/README.md) | J1 USB_A (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [adafruit](../../navigation/functional_block/memory/flash/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/memory/flash/adafruit/adaf_caf987/README.md) | U3 W25Q16JV (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caf987&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_caf987](../../navigation/functional_block/test/contact/adafruit/adaf_caf987/README.md) | TP1 TestPoint (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J5 takes four differential pairs through eight series resistors. SW2 connects to FLASH_CS via R3. SW1 controls RUN_RST. TP1 reaches SPARE_IO.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 159 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

missing pad J1.5 | split or absent net GND at J1.5 | terminal difference GND [('J1', '5')] | J1 pin 5 is grounded in the schematic but has no numbered board pad. Verify the USB footprint.
<!-- catalogue-blocks:end -->
