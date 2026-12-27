# Adafruit LM73100 Ideal Diode Breakout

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

OOMP matched **11 of 16 eligible references (68.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_22_nano_farad`](https://oom.lt/electronic_capacitor_0603_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$9 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R2 | 580K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 87K | 0603-NO | The exact normalized component is not present in the OOMP parts directory. |
| U1 | LM73100RPWR | IC_LM73100RPWR | No supported OOMP component family could be inferred. |
| X1 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | 3.5mm | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-LM73100-Ideal-Diode-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_lm73100_ideal_diode_breakout_pcb_adafruit_lm73100_ideal_diode_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_switch](../../navigation/board_pattern/power_switch/README.md) / [ideal_diode](../../navigation/board_pattern/power_switch/ideal_diode/README.md) / [adafruit](../../navigation/board_pattern/power_switch/ideal_diode/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit LM73100 Ideal Diode Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Ideal diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ideal_diode](../../navigation/functional_block/power_supply/ideal_diode/README.md) / [lm73100](../../navigation/functional_block/power_supply/ideal_diode/lm73100/README.md) / [adafruit](../../navigation/functional_block/power_supply/ideal_diode/lm73100/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/power_supply/ideal_diode/lm73100/adafruit/adaf_ee6433/README.md) | U1 LM73100RPWR (unmatched) · [C1 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B2 · Window thresholds](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_divider](../../navigation/functional_block/power_supply/voltage_divider/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_divider/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/power_supply/voltage_divider/adafruit/adaf_ee6433/README.md) | [R1 1Meg](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R2 580K](https://oom.lt/electronic_resistor_0603_580000_ohm) (candidate) · [R3 87K](https://oom.lt/electronic_resistor_0603_87000_ohm) (candidate) |
| [B3 · DVDT branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [slew_control](../../navigation/functional_block/power_supply/slew_control/README.md) / [adafruit](../../navigation/functional_block/power_supply/slew_control/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/power_supply/slew_control/adafruit/adaf_ee6433/README.md) | [C3 22nF](https://oom.lt/electronic_capacitor_0603_22_nano_farad) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B8 · Current monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [current_monitor](../../navigation/functional_block/power_supply/current_monitor/README.md) / [adafruit](../../navigation/functional_block/power_supply/current_monitor/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/power_supply/current_monitor/adafruit/adaf_ee6433/README.md) | [R8 1.5K](https://oom.lt/electronic_resistor_0402_1500_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/indicator/status/power/adafruit/adaf_ee6433/README.md) | [D1 Green](https://oom.lt/electronic_led_0603_green) · [R4 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · SJ1 SOLDERJUMPERCLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/connector/header/adafruit/adaf_ee6433/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_ee6433](../../navigation/functional_block/connector/terminal/adafruit/adaf_ee6433/README.md) | X1 3.5mm (unmatched) |
| [B7 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee6433&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_fa3245](../../navigation/functional_block/connector/terminal/adafruit/adaf_fa3245/README.md) | X2 3.5mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 IN and OUT reach separate terminals. R1 to R3 tap EN and OVLO. D1 monitors VOUT via SJ1. PG and PGTH go separately to JP1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 45 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN` | control | 4 | B5, B2, B1 | 10.62 |
| `GND` | return | 10 | B1, B5, B2, B4, B3, B8, B6, B7 | 7.11 |
| `PGOOD` | control | 2 | B5, B1 | 5.90 |
| `VIN` | supply | 5 | B1, B5, B2, B6 | 30.30 |
| `VOUT` | supply | 5 | B1, B5, B4, B7 | 18.63 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
