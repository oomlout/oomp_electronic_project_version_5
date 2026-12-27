# Adafruit Proto Doubler PiCowbell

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

OOMP matched **18 of 25 eligible references (72.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 87 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_19_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$7, U$15, U$16 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| CB2 | PICOWBELL_DUALSMTTHM | PICOWBELL_DUALSMTTHM | Component family was inferred, but package size was not. |
| ENA_SW0 | SPDT_RA | SPDT_SMT_SSSS811101 | No supported OOMP component family could be inferred. |
| Q3 | DMG3415UFY | DFN2015-3 | Component family was inferred, but package size was not. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |
| U1 | MCP73831T-2ACI/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| X3 | JST_2PH | JSTPH2_BATT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Proto-Doubler-PiCowbell-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_proto_doubler_pi_cowbell_pcb_adafruit_proto_doubler_pi_cowbell_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [carrier](../../navigation/board_pattern/carrier/README.md) / [picowbell](../../navigation/board_pattern/carrier/picowbell/README.md) / [adafruit](../../navigation/board_pattern/carrier/picowbell/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Proto Doubler Pi Cowbell modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [adafruit](../../navigation/functional_block/battery/charger/mcp73831/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/battery/charger/mcp73831/adafruit/adaf_95be97/README.md) | U1 MCP73831T-2ACI/OT (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B2 · Charge programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charge_program](../../navigation/functional_block/battery/charge_program/README.md) / [adafruit](../../navigation/functional_block/battery/charge_program/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/battery/charge_program/adafruit/adaf_95be97/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Battery switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [adafruit](../../navigation/functional_block/power_supply/load_switch/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/power_supply/load_switch/adafruit/adaf_95be97/README.md) | Q3 DMG3415UFY (unmatched) · [R5 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_95be97/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Rail isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [adafruit](../../navigation/functional_block/power_supply/rail_isolation/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/power_supply/rail_isolation/adafruit/adaf_95be97/README.md) | SJ2 SOLDERJUMPERCLOSED (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [charge](../../navigation/functional_block/indicator/status/charge/README.md) / [adafruit](../../navigation/functional_block/indicator/status/charge/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/indicator/status/charge/adafruit/adaf_95be97/README.md) | [LED1 ORANGE](https://oom.lt/electronic_led_0603) · [R1 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) · [LED2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 22K](https://oom.lt/electronic_resistor_0402_22000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [adafruit](../../navigation/functional_block/configuration/enable/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/configuration/enable/adafruit/adaf_95be97/README.md) | ENA_SW0 SPDT_RA (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/connector/battery/adafruit/adaf_95be97/README.md) | X3 JST_2PH (unmatched) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/connector/header/adafruit/adaf_95be97/README.md) | [JP5 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95be97_b8](../../navigation/functional_block/connector/header/adafruit/adaf_95be97_b8/README.md) | [JP6 HEADER-1X19](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_19_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95be97_b9](../../navigation/functional_block/connector/header/adafruit/adaf_95be97_b9/README.md) | [JP1 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_95be97_b10](../../navigation/functional_block/connector/header/adafruit/adaf_95be97_b10/README.md) | [JP2 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B11 · Stemma qt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_95be97/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B12 · Picowbell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [picowbell](../../navigation/functional_block/connector/picowbell/README.md) / [adafruit](../../navigation/functional_block/connector/picowbell/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/connector/picowbell/adafruit/adaf_95be97/README.md) | CB1 PICOWBELL_DUALSMTTHM (unmatched) |
| [B13 · Picowbell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [picowbell](../../navigation/functional_block/connector/picowbell/README.md) / [adafruit](../../navigation/functional_block/connector/picowbell/adafruit/README.md) / [adaf_95be97_b13](../../navigation/functional_block/connector/picowbell/adafruit/adaf_95be97_b13/README.md) | CB2 PICOWBELL_DUALSMTTHM (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95be97&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_95be97](../../navigation/functional_block/programming/reset/adafruit/adaf_95be97/README.md) | SW1 RA Tact (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X3.2 is VBAT. SJ2 separates U1 VBAT from X3. Q3 drain is VBAT, source VSYS and gate VBUS. SW1 and ENA_SW0 have separate functions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 445 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Reconstruct PR1 through PR23, each with two wires and three vias but no schematic contacts. Three additional single vias are separate.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 11 | B12, B13, B11, B10, B8 | 62.23 |
| `GND` | return | 95 | B1, B14, B12, B13, B11, B5, B9, B10, B7, B8, B4, B2, B3, B16, B6 | 374.02 |
| `Net-(U1-PROG)` | control | 3 | B2, B1 | 2.64 |
| `Net-(U1-STAT)` | control | 3 | B4, B1 | 2.38 |
| `Net-(U1-VBAT)` | supply | 2 | B15, B1 | 2.84 |
| `VBAT` | supply | 4 | B14, B3, B15, B6 | 11.34 |
| `VBUS` | supply | 14 | B1, B12, B13, B10, B4, B3 | 65.15 |
| `VREF` | reference_or_sense | 10 | B12, B13, B10, B8 | 40.24 |
| `VSYS` | supply | 11 | B12, B13, B10, B8, B3 | 49.14 |
| `~{EN}` | control | 11 | B12, B13, B5, B10, B8 | 87.34 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
